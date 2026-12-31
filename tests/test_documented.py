from markupsafe import Markup

def test_striptags_normalizes_whitespace_between_words():
    assert Markup("North <i></i> South").striptags() == "North South"
    assert Markup("North South").striptags() == "North South"
