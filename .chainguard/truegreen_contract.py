def verify():
    from markupsafe import Markup
    return Markup("North <i></i> South").striptags() == "North South"
