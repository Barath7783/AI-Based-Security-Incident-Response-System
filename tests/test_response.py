from services.response_service import get_recommendations

def test_response_exists():
    actions = get_recommendations("Malware")
    assert len(actions) > 0
