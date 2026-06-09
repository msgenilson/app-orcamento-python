import locale


def money_format(valor):
    return "R$ " + locale.format_string("%.2f", valor, grouping=True)


def numeric_format(valor):
    return locale.format_string("%.2f", valor, grouping=True)


def quantidade_format(valor):
    return locale.format_string("%.2f", valor, grouping=True)
