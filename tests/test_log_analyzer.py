from  src.log_analyzer import analyze_log

def test_analyzer_log():
    info, warning, error, errors = analyze_log("logs/server.log")


    assert info == 5
    assert warning == 2
    assert error == 3
