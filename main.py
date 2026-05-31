import time
import uuid
import sqlite3
import db_setup
from playwright.sync_api import sync_playwright

TARGET_SKILLS = ['Python', 'SQL', 'Excel', 'Tableau', 'Power BI', 'Azure', 'AWS', 'Spark']

def harvest_page_data(page, company, card_selector, title_selector):
    """Extracts job data from the currently visible page layer."""
    extracted = []
    try:
        page.wait_for_selector(card_selector, timeout=8000)
        cards = page.locator(card_selector).all()
        
        for card in cards:
            try:
                title = card.locator(title_selector).text_content(timeout=1500).strip()
                full_text = card.text_content(timeout=1500).strip()
                
                if title:
                    extracted.append({
                        "id": str(uuid.uuid4())[:8],
                        "company": company,
                        "title": title,
                        "content_to_scan": full_text
                    })
            except Exception:
                continue
    except Exception:
        pass
    return extracted

def run_enterprise_pipeline():
    print("🚀 Initializing Multi-Page Headless Browser Clusters...")
    db_setup.init_db()
    
    all_jobs = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        # ==========================================
        # --- AMAZON MULTI-PAGE SWEEP ---
        # ==========================================
        print("\n🔍 Sweeping Amazon Jobs Portal...")
        amazon_url = "https://www.amazon.jobs/en/search?base_query=Data&loc_query=India&country=IND"
        page.goto(amazon_url, wait_until="domcontentloaded")
        time.sleep(5)
        
        amazon_pages_scraped = 0
        max_pages = 3  # Safety limit to avoid bot bans while gathering a deep trend history
        
        while amazon_pages_scraped < max_pages:
            amazon_pages_scraped += 1
            print(f"   ↳ Scraping Amazon Page {amazon_pages_scraped}...")
            
            # Extract current visible cards
            page_data = harvest_page_data(page, "Amazon", ".job-tile", "h3.job-title")
            all_jobs.extend(page_data)
            print(f"     Captured {len(page_data)} jobs from this page.")
            
            # Look for and click the "Next" button pagination element
            # Amazon utilizes the text indicator or arrow icon button for next page routing
            next_btn = page.locator("button.next-page, [aria-label='Next page']").first
            
            if next_btn.is_visible() and next_btn.is_enabled():
                try:
                    next_btn.click()
                    time.sleep(4) # Breathing room for the next AJAX page layout to populate
                except Exception:
                    print("     No further accessible Amazon pages or interface changed.")
                    break
            else:
                print("     Reached the final page of Amazon listings.")
                break

        # ==========================================
        # --- MICROSOFT SYSTEM RUN ---
        # ==========================================
        print("\n🔍 Sweeping Microsoft Careers Portal...")
        ms_url = "https://careers.microsoft.com/v2/global/en/search.html?q=Data"
        page.goto(ms_url, wait_until="domcontentloaded")
        time.sleep(5)
        
        # Capturing initial view matrix layer
        ms_data = harvest_page_data(page, "Microsoft", ".ms-search-result-item", "h3")
        all_jobs.extend(ms_data)
        print(f"   ↳ Captured {len(ms_data)} initial jobs from Microsoft front interface.")

        browser.close()
        
    # --- PROCESSING & DATABASE STORAGE ---
    conn = sqlite3.connect('job_data.db')
    cursor = conn.cursor()
    
    saved_counter = 0
    for job in all_jobs:
        cursor.execute('''
            INSERT OR IGNORE INTO corporate_jobs (id, company, title, location)
            VALUES (?, ?, ?, 'India')
        ''', (job['id'], job['company'], job['title']))
        
        text_block = job.get('content_to_scan', '')
        for skill in TARGET_SKILLS:
            if skill.lower() in text_block.lower():
                cursor.execute('''
                    INSERT OR IGNORE INTO market_skills (job_id, skill_name)
                    VALUES (?, ?)
                ''', (job['id'], skill))
        saved_counter += 1
        
    conn.commit()
    print(f"\n✓ Pipeline complete. Processed and full-text scanned a combined total of {saved_counter} listings.")
    
    # --- DISPLAYING MATRIX INSIGHTS ---
    print("\n======================= DEEP SWEEP DEMAND MATRIX =======================")
    cursor.execute('''
        SELECT skill_name, COUNT(job_id) as appearance_volume 
        FROM market_skills 
        GROUP BY skill_name 
        ORDER BY appearance_volume DESC
    ''')
    rows = cursor.fetchall()
    
    if not rows:
        print("💡 No direct tool keywords mapped in current multi-page dataset.")
    else:
        print(f"{'Target Tooling Skill':<25} | {'Aggregated Job Frequency':<15}")
        print("-" * 55)
        for row in rows:
            print(f"{row[0]:<25} | {row[1]:<15}")
    print("=======================================================================\n")
    conn.close()

if __name__ == '__main__':
    run_enterprise_pipeline()