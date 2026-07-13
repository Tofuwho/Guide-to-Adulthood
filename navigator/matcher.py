import re
from navigator.models import GovService

# Common English and Tagalog stop words in service inquiries
STOP_WORDS = {
    'paano', 'kumuha', 'ng', 'sa', 'ang', 'mga', 'para', 'na', 'namin', 'inyo', 'at',
    'how', 'to', 'get', 'need', 'i', 'want', 'for', 'the', 'a', 'an', 'of', 'in',
    'is', 'are', 'do', 'does', 'please', 'paki', 'kuha', 'makakuha', 'gusto', 'ko',
    'application', 'apply', 'applying', 'register', 'registration', 'registering'
}

def clean_and_tokenize(text):
    if not text:
        return []
    # Lowercase and replace non-alphanumeric (except hyphens) with spaces
    cleaned = re.sub(r'[^a-zA-Z0-9\-]', ' ', text.lower())
    # Split by spaces and filter out empty strings and stop words
    tokens = [w for w in cleaned.split() if w and w not in STOP_WORDS]
    # Fallback to keeping stop words if token list ends up empty
    if not tokens:
        tokens = [w for w in cleaned.split() if w]
    return tokens

def match_query(query_text):
    if not query_text:
        return None
        
    query_tokens = clean_and_tokenize(query_text)
    if not query_tokens:
        return None
        
    best_service = None
    highest_score = 0.0
    
    # Iterate through all seeded services
    services = GovService.objects.all()
    
    for service in services:
        score = 0.0
        
        # 1. Match against service name tokens
        name_tokens = clean_and_tokenize(service.service_name)
        for q_tok in query_tokens:
            if q_tok in name_tokens:
                score += 3.0
            else:
                # Partial match (e.g. "cert" in "certificate")
                for n_tok in name_tokens:
                    if len(q_tok) > 2 and (q_tok in n_tok or n_tok in q_tok):
                        score += 1.5
                        
        # 2. Match against agency name tokens
        agency_tokens = clean_and_tokenize(service.agency)
        for q_tok in query_tokens:
            if q_tok in agency_tokens:
                score += 1.5
                
        # 3. Match against synonyms
        synonym_list = service.synonyms or []
        for syn in synonym_list:
            syn_tokens = clean_and_tokenize(syn)
            
            # Sub-token matching
            for q_tok in query_tokens:
                if q_tok in syn_tokens:
                    score += 2.5
            
            # Exact synonym phrase match or full substring match
            cleaned_query = ' '.join(query_tokens)
            cleaned_syn = ' '.join(syn_tokens)
            if cleaned_syn and (cleaned_syn == cleaned_query or cleaned_syn in cleaned_query or cleaned_query in cleaned_syn):
                score += 4.5
                
        if score > highest_score:
            highest_score = score
            best_service = service
            
    # If the highest score is sufficient, return the service
    # Threshold 1.5 ensures we matched at least one substantial keyword
    if highest_score >= 1.5:
        return best_service
        
    return None
