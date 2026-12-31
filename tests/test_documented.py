from markupsafe import Markup

def test_striptags_normalizes_whitespace_between_words():
    assert Markup("North <i></i> South").striptags() == "North South"
