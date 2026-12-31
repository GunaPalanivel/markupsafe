def observe():
    from markupsafe import Markup
    return Markup("North <i></i> South").striptags()
