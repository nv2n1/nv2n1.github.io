---
title: "tk_popup(3)"
name: "tk_popup"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_popup/"
description: "tk_popup – Post a popup menu"
---

<p>tk_popup – Post a popup menu</p> <h2>SYNOPSIS</h2>
<p>tk_popup menu x y ?entry?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This procedure posts a menu at a given position on the screen and configures Tk so that the menu and its cascaded children can be traversed with the mouse or the keyboard. <i>Menu</i> is the name of a menu widget and <i>x</i> and <i>y</i> are the root coordinates at which to display the menu. If <i>entry</i> is omitted or an empty string, the menu's upper left corner is positioned at the given point. Otherwise <i>entry</i> gives the index of an entry in <i>menu</i> and the menu will be positioned so that the entry is positioned over the given point.</p> <h2>EXAMPLE</h2>
<p>How to attach a simple popup menu to a widget.</p> <pre># Create a menu
set m [menu .popupMenu]
$m add command -label &quot;Example 1&quot; -command bell
$m add command -label &quot;Example 2&quot; -command bell
# Create something to attach it to
pack [label .l -text &quot;Click me!&quot;]
# Arrange for the menu to pop up when the label is clicked
bind .l &lt;1&gt; {<b>tk_popup</b> .popupMenu %X %Y}</pre> <h2>SEE ALSO</h2>
<p>bind(3tk), menu(3tk), tk_optionMenu(3tk)</p> <h2>KEYWORDS</h2>
<p>menu, popup</p>
