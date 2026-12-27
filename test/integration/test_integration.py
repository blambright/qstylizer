# coding: utf-8

import pytest
import textwrap


def test_style(css):
    assert css._parent is None
    assert css.QWidget == css.QWidget.item._parent


def test_style_recursive(css):
    css["test"].setValue(3)
    assert css["test"].value == 3
    css.QWidget.color.setValue("green")
    assert css.QWidget.color.value == "green"
    assert css["QWidget"]["color"].value == "green"
    css["QWidget"]["color"].setValue("blue")
    assert css["QWidget"]["color"].value == "blue"
    assert css.QWidget.color.value == "blue"


def test_delete_style(css):
    css.QWidget.color.setValue("blue")
    assert "color" in css.QWidget.keys()
    del css.QWidget.color
    assert "color" not in css.QWidget.keys()
    css.QWidget["color"].setValue("blue")
    assert "color" in css.QWidget.keys()
    del css.QWidget["color"]
    assert "color" not in css.QWidget.keys()


def test_subcontrol(css):
    import qstylizer.style
    assert type(css.QWidget.item) == qstylizer.style.SubControlRule


def test_pseudo_state(css):
    import qstylizer.style
    assert type(css.QWidget.item.selected) == qstylizer.style.PseudoStateRule


def test_selector(css):
    assert css.QCheckBox.indicator.selector == "QCheckBox::indicator"
    assert css.QCheckBox.indicator.unchecked.selector == "QCheckBox::indicator:unchecked"
    assert css.QCheckBox.indicator.unchecked.hover.selector == "QCheckBox::indicator:unchecked:hover"
    assert css["Object"]["subcontrol"]["pseudostate"].selector == "Object::subcontrol:pseudostate"
    assert css["Object::subcontrol:pseudostate"].selector == "Object::subcontrol:pseudostate"
    assert css.QLineEdit['[echoMode="2"]'].selector == "QLineEdit[echoMode=\"2\"]"
    assert css["Object"]["::subcontrol"][":pseudostate"].selector == "Object::subcontrol:pseudostate"
    assert css["QWidget#objectName"].selector == "QWidget#objectName"


def test_style_list(css):
    css["QCheckBox, QLineEdit, QFrame"].border = "none"
    css["QWidget,#objectName"].border = "none"
    css["*,\nQCheckBox::subcontrol:pseudostate"].margin = "none"
    assert "QCheckBox" in css.keys()
    assert "QLineEdit" in css.keys()
    assert "QWidget" in css.keys()
    assert "#objectName" in css.keys()
    assert "border" in css.QWidget.keys()
    assert "border" in css.QLineEdit.keys()
    assert "margin" in css["QCheckBox::subcontrol:pseudostate"].keys()
    assert css.toString() == textwrap.dedent(
        """
        * {
            margin: none;
        }
        QCheckBox {
            border: none;
        }
        QLineEdit {
            border: none;
        }
        QFrame {
            border: none;
        }
        QWidget {
            border: none;
        }
        #objectName {
            border: none;
        }
        QCheckBox::subcontrol:pseudostate {
            margin: none;
        }
        """
    )[1:]


def test_style_style(css):
    css.QCheckBox.indicator.unchecked.hover.border.setValue("none")
    css.QCheckBox.indicator.unchecked.hover.color.setValue("green")
    assert css.QCheckBox.indicator.unchecked.hover.toString() == \
           "QCheckBox::indicator:unchecked:hover {\n    border: none;\n    color: green;\n}\n"


def test_to_string_recursive(css):
    css.border.setValue("none")
    css.QFrame.border.setValue("1px solid green")
    css.QFrame.color.setValue("green")
    css.QCheckBox.border.setValue("1px solid green")
    css.QCheckBox.color.setValue("green")
    css.QCheckBox.indicator.backgroundColor.setValue("red")
    css.QCheckBox.indicator.unchecked.border.setValue("none")
    css.QCheckBox.indicator.unchecked.backgroundColor.setValue("rgb(0,20,0)")
    css.QCheckBox.indicator.unchecked.hover.backgroundColor.setValue("purple")
    css.QLineEdit['[echoMode="2"]']["lineedit-password-character"].setValue(9679)
    css["QCheckBox::indicator:unchecked"].margin.setValue(0)
    assert css.toString() == textwrap.dedent(
        """
        * {
            border: none;
        }
        QFrame {
            border: 1px solid green;
            color: green;
        }
        QCheckBox {
            border: 1px solid green;
            color: green;
        }
        QCheckBox::indicator {
            background-color: red;
        }
        QCheckBox::indicator:unchecked {
            border: none;
            background-color: rgb(0,20,0);
            margin: 0;
        }
        QCheckBox::indicator:unchecked:hover {
            background-color: purple;
        }
        QLineEdit[echoMode="2"] {
            lineedit-password-character: 9679;
        }
        """
    )[1:]


def test_empty_style(css):
    css.QCheckBox.indicator.border.setValue("none")
    assert css.QCheckBox.toString() == ""


def test_subcontrol_options():
    import qstylizer.descriptor.subcontrol
    assert 'add-line' in qstylizer.descriptor.subcontrol.SubControlParent.get_attr_options()


def test_pseudostate_options():
    import qstylizer.descriptor.pseudostate
    assert 'minimized' in qstylizer.descriptor.pseudostate.PseudoStateParent.get_attr_options()


def test_prop_semicolon(css):
    css.QComboBox.color.setValue("red;")
    assert css.QComboBox.color.value == "red"


# def test_deepcopy(css):
#     import copy
#     css.QCheckBox.indicator.hover.border.setValue("none"
#     css.QCheckBox.indicator.backgroundColor.setValue("red"
#     indicator.setValue(copy.deepcopy(css.QCheckBox.indicator)
#     indicator.color.setValue("yellow"
#     indicator.hover.border.setValue("1px solid green"
#     assert indicator is not css.QCheckBox.indicator
#     assert "color" in indicator.keys()
#     assert "color" not in css.QCheckBox.indicator.keys()
#     assert css.QCheckBox.indicator.hover.border == "none"
#     assert indicator.hover.border == "1px solid green"
#
#
# def test_assign_subcontrol(css):
#     import qstylizer.style
#     subcontrol.setValue(qstylizer.style.SubControlRule("indicator")
#     subcontrol.backgroundColor.setValue("red"
#     subcontrol.unchecked.border.setValue("none"
#     subcontrol.unchecked.backgroundColor.setValue("rgb(0,20,0)"
#     subcontrol.unchecked.hover.backgroundColor.setValue("purple"
#
#     css.QComboBox.indicator.setValue(subcontrol
#     css.QCheckBox.indicator.setValue(subcontrol
#
#     assert css.QCheckBox.indicator is not css.QComboBox.indicator
#     assert css.QCheckBox.indicator.selector == "QCheckBox::indicator"
#     assert css.QComboBox.indicator.selector == "QComboBox::indicator"


def test_child_class_style(css):
    css.QWidget.color.setValue("red")
    css["QWidget QFrame"].backgroundColor.setValue("green")
    css.QFrame.color.setValue("black")
    assert css.toString() == textwrap.dedent(
        """
        QWidget {
            color: red;
        }
        QWidget QFrame {
            background-color: green;
        }
        QFrame {
            color: black;
        }
        """
    )[1:]


def test_unscoped_style(css):
    css.backgroundColor.setValue("red")
    css.border.setValue("none")
    assert css.toString() == textwrap.dedent(
        """
        background-color: red;
        border: none;
        """
    )[1:]


def test_global_style(css):
    css.backgroundColor.setValue("red")
    css.border.setValue("none")
    css.QWidget.indicator.border.setValue("1px solid green")
    assert css.toString() == textwrap.dedent(
        """
        * {
            background-color: red;
            border: none;
        }
        QWidget::indicator {
            border: 1px solid green;
        }
        """
    )[1:]


def test_not_operator(css):
    import qstylizer.style
    css.QWidget.indicator["!selected"].color.setValue("green")
    assert type(css.QWidget.indicator["!selected"]) == qstylizer.style.PseudoStateRule
    assert css.toString() == textwrap.dedent(
        """
        QWidget::indicator:!selected {
            color: green;
        }
        """
    )[1:]


def test_pseudostate_prop_same_name(css):
    css.QWidget.top.setValue(0)
    css.QWidget.right.setValue(0)
    css.QWidget.bottom.setValue(0)
    css.QWidget.left.setValue(0)
    css.QTabBar.tab.top.color.setValue("red")
    assert css.toString() == textwrap.dedent(
        """
        QWidget {
            top: 0;
            right: 0;
            bottom: 0;
            left: 0;
        }
        QTabBar::tab:top {
            color: red;
        }
        """
    )[1:]


def test_pseudoprop_set(css):
    css.QWidget.tab.top.setValue("0")
    css.QWidget.tab.top.color.setValue("green")
    assert css.toString() == textwrap.dedent(
        """
        QWidget::tab {
            top: 0;
        }
        QWidget::tab:top {
            color: green;
        }
        """
    )[1:]


def test_add_child_rule(css):
    css.QCheckBox.indicator.backgroundColor.setValue("red")
    assert len(css._child_rules) == 3
    assert css.QCheckBox in css._child_rules.values()
    assert css.QCheckBox.indicator in css._child_rules.values()


def test_set_values(css):
    css.QToolButton.setValues(
        border="1px transparent lightblue",
        borderRadius="3px",
        margin="1px",
        padding="3px",
    )
    assert css.QToolButton.border.value == "1px transparent lightblue"


def test_global_object_prop(css):
    css["*"].color.setValue("green")
    css["*[test=\"2\"]"].color.setValue("red")
    assert css.toString() == textwrap.dedent(
        """
        * {
            color: green;
        }
        *[test="2"] {
            color: red;
        }
        """
    )[1:]


def test_global_scope(css):
    css["*"].color.setValue("red")
    css.backgroundColor.setValue("green")
    assert css.toString() == textwrap.dedent(
        """
        * {
            color: red;
            background-color: green;
        }
        """
    )[1:]


def test_update_overwrite():
    import qstylizer.parser

    style1 = """
    QWidget {
        background-color: blue;
    }
    """
    style2 = """
    QWidget {
        background-color: red;
    }
    """
    qss1 = qstylizer.parser.parse(style1)
    qss2 = qstylizer.parser.parse(style2)

    qss1.update(qss2)

    assert qss1.toString() == qss2.toString()


def test_update_overwrite_and_append():
    import qstylizer.parser

    style1 = """
    QWidget {
        background-color: blue;
    }
    QMenuBar {
        color: yellow;
    }
    """
    style2 = """
    QWidget {
        background-color: red;
    }
    QTabBar {
        color: green;
    }
    """
    qss1 = qstylizer.parser.parse(style1)
    qss2 = qstylizer.parser.parse(style2)

    qss1.update(qss2)

    assert qss1.toString() == textwrap.dedent(
        """
        QWidget {
            background-color: red;
        }
        QMenuBar {
            color: yellow;
        }
        QTabBar {
            color: green;
        }
        """
    )[1:]


def test_update_nested():
    import qstylizer.parser

    style1 = """
    QWidget {
        color: yellow;
    }
    QWidget:item {
        color: white;
    }
    """
    style2 = """
    QWidget {
        background-color: red;
    }
    QWidget:item:selected {
        background-color: blue;
    }
    """

    qss1 = qstylizer.parser.parse(style1)
    qss2 = qstylizer.parser.parse(style2)

    qss1.update(qss2)

    assert qss1.toString() == textwrap.dedent(
        """
        QWidget {
            color: yellow;
            background-color: red;
        }
        QWidget:item {
            color: white;
        }
        QWidget:item:selected {
            background-color: blue;
        }
        """
    )[1:]

    assert qss1.QWidget.color.value == "yellow"


@pytest.mark.parametrize(
    "selector",
    [
        "QWidget QWidget QWidget",
        "QDialog QFrame QFrame",
    ],
)
def test_parse_repeated_descendants(selector):
    import qstylizer.parser

    qss = qstylizer.parser.parse(selector + " { color: red; }")
    assert qss.toString() == selector + " {\n    color: red;\n}\n"


def test_style_list_descendant_selectors(css):
    css[
        "QTableView QTableCornerButton::section, QComboBox QAbstractItemView"
    ].padding = "0px"
    css["QTableView   QLineEdit,\tQHeaderView\r\nQFrame"].margin = "1px"
    assert css.toString() == textwrap.dedent(
        """
        QTableView QTableCornerButton::section {
            padding: 0px;
        }
        QComboBox QAbstractItemView {
            padding: 0px;
        }
        QTableView QLineEdit {
            margin: 1px;
        }
        QHeaderView QFrame {
            margin: 1px;
        }
        """
    )[1:]


def test_delete_rule():
    import qstylizer.parser

    css = qstylizer.parser.parse(
        "QWidget { color: red; } QWidget:hover { color: blue; }"
        "QLabel { color: green; } QLabel::item { color: black; }"
    )
    del css.QWidget
    del css.QLabel["item"]

    assert css.toString() == "QLabel {\n    color: green;\n}\n"


def test_pop_and_clear_rules():
    import qstylizer.parser

    css = qstylizer.parser.parse(
        "QWidget { color: red; } QLabel { color: green; }"
        "QFrame { color: blue; }"
    )
    css.pop("QWidget")
    css.popitem()

    assert css.toString() == "QLabel {\n    color: green;\n}\n"

    css.clear()

    assert css.toString() == ""


@pytest.mark.parametrize(
    "selector, prop, val, expected",
    [
        (
            "QTableView QLineEdit,",
            "padding",
            "0px",
            "QTableView QLineEdit {\n    padding: 0px;\n}\n",
        ),
        (
            ", QTableView QLineEdit",
            "padding",
            "0px",
            "QTableView QLineEdit {\n    padding: 0px;\n}\n",
        ),
        (
            " , QWidget , ",
            "color",
            "red",
            "QWidget {\n    color: red;\n}\n",
        ),
        (
            "QWidget, , QFrame",
            "color",
            "red",
            "QWidget {\n    color: red;\n}\nQFrame {\n    color: red;\n}\n",
        ),
    ],
    ids=[
        "trailing-comma",
        "leading-comma",
        "surrounding-commas",
        "repeated-comma",
    ],
)
def test_style_list_empty_comma_segments(css, selector, prop, val, expected):
    css[selector][prop] = val
    assert css.toString() == expected


def test_update_nested_overwrite():
    import qstylizer.parser

    css = qstylizer.parser.parse("QWidget:hover { color: red; margin: 1px; }")
    other = qstylizer.parser.parse("QWidget:hover { color: blue; }")

    css.update(other)

    assert css.toString() == (
        "QWidget:hover {\n    color: blue;\n    margin: 1px;\n}\n"
    )


def test_update_global_properties():
    import qstylizer.style

    css = qstylizer.style.StyleSheet()
    css.color.setValue("red")
    other = qstylizer.style.StyleSheet()
    other.color.setValue("blue")
    other.margin.setValue("1px")

    css.update(other)

    assert css.toString() == "color: blue;\nmargin: 1px;\n"


def test_update_rule():
    import qstylizer.parser

    css = qstylizer.parser.parse("QWidget { color: red; }")
    other = qstylizer.parser.parse(
        "QLabel { margin: 1px; } QLabel:hover { color: blue; }"
    )

    css.QWidget.update(other.QLabel)

    assert css.toString() == (
        "QWidget {\n    color: red;\n    margin: 1px;\n}\n"
        "QWidget:hover {\n    color: blue;\n}\n"
    )


def test_parse_descendant_selectors():
    import qstylizer.parser

    stylesheet = """
    QTableView QTableCornerButton::section,
    QComboBox QAbstractItemView,
    QTableView QLineEdit {
        padding: 0px;
    }
    QTableView
    QHeaderView::section {
        color: red;
    }
    QTableView   QPushButton,\tQDialog\r\nQLabel {
        margin: 2px;
    }
    """
    qss = qstylizer.parser.parse(stylesheet)
    assert qss.toString() == textwrap.dedent(
        """
        QTableView QTableCornerButton::section {
            padding: 0px;
        }
        QComboBox QAbstractItemView {
            padding: 0px;
        }
        QTableView QLineEdit {
            padding: 0px;
        }
        QTableView QHeaderView::section {
            color: red;
        }
        QTableView QPushButton {
            margin: 2px;
        }
        QDialog QLabel {
            margin: 2px;
        }
        """
    )[1:]


@pytest.mark.parametrize(
    "stylesheet, expected",
    [
        (
            "QTableView QLineEdit, { padding: 0px; }",
            "QTableView QLineEdit {\n    padding: 0px;\n}\n",
        ),
        (
            ", QTableView QLineEdit { padding: 0px; }",
            "QTableView QLineEdit {\n    padding: 0px;\n}\n",
        ),
        (
            "QWidget, { color: red; }",
            "QWidget {\n    color: red;\n}\n",
        ),
        (
            " , QWidget , { color: red; }",
            "QWidget {\n    color: red;\n}\n",
        ),
        (
            "QWidget, , QFrame { color: red; }",
            "QWidget {\n    color: red;\n}\nQFrame {\n    color: red;\n}\n",
        ),
    ],
    ids=[
        "trailing-comma-descendant",
        "leading-comma-descendant",
        "trailing-comma-single",
        "surrounding-commas-single",
        "repeated-comma",
    ],
)
def test_parse_empty_comma_segments(stylesheet, expected):
    import qstylizer.parser

    qss = qstylizer.parser.parse(stylesheet)
    assert qss.toString() == expected


@pytest.mark.parametrize(
    "selector",
    [
        "#my_name",
        "#my-name:hover",
        "QFrame#my_name",
        "QDialog #is_not_ok",
        "#main-window QPushButton",
        'QWidget[accessibleName="a b"]',
        'QWidget[accessibleName="a-b"]',
        '*[cssClass="x.y"]',
        'QPushButton[text="#1"]:hover',
        'QLabel[text="a]b"]',
        'QDialog *[cssClass="a-b"]',
        "QPushButton[flat]",
    ],
)
def test_parse_keeps_object_names_and_properties(selector):
    import qstylizer.parser

    qss = qstylizer.parser.parse(selector + " { color: red; }")
    assert qss.toString() == selector + " {\n    color: red;\n}\n"
