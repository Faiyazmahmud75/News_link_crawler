from db.supabase_client import get_supabase_client

supabase = get_supabase_client()

def get_urls_by_source(source_name, batch_size=500):
    """
    Fetch all URLs from a specific source in batches.
    Returns a full list of URLs.
    """
    all_urls = []
    offset = 0

    while True:
        print(f"Fetching {batch_size} URLs from offset {offset}...", end="\r", flush=True)
        response = supabase.table("news_links") \
            .select("url") \
            .eq("source", source_name) \
            .range(offset, offset + batch_size - 1) \
            .execute()

        if response.data:
            all_urls.extend([row['url'] for row in response.data])
            if len(response.data) < batch_size:
                break  # last batch received
            offset += batch_size
        else:
            break  

    return all_urls


def mark_url_as_filtered(url: str):
    """Mark the URL as filtered"""
    return supabase.table("news_links") \
        .update({
            "is_filtered": True
        }).eq("url", url).execute()

def mark_url_as_invalid(url: str):
    """Mark the URL as invalid """
    return supabase.table("news_links") \
        .update({
            "is_valid": False
        }).eq("url", url).execute()

def get_invalid_urls(source=None):
    """Fetch invalid URLs by source"""
    query = supabase.table("news_links").select("url").eq("is_valid", False)
    if source:
        query = query.eq("source", source)
    return query.execute().data
