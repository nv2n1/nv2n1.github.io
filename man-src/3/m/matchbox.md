---
title: "matchbox(3)"
name: "matchbox"
section: "3"
letter: "m"
url: "/docs/linux/man/3-matchbox/"
description: "matchbox – text field with popdown selection and completion lists"
---

<p>matchbox – text field with popdown selection and completion lists</p> <h2>SYNOPSIS</h2>
<p>package require Tk 8.6.3</p><p>package require matchbox 1.0</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ttk::matchbox</b> widget is an extension of the regular ttk::combobox widget. It can be used wherever a ttk::combobox is currently used, without any other changes to the code.</p>
<p>The difference between the <b>ttk::matchbox</b> widget and the ttk::combobox widget is in the interaction with the user. An empty <b>ttk::matchbox</b> looks just like a ttk::combobox. However, when there is any text in the <b>ttk::matchbox</b>, an icon appears on the right-hand side of the text field. The user can click this icon to erase the text.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>If the <b>-matchcommand</b> option is specified, an additional drop-down list may be displayed showing possible completions for the entered string.</p>
<p>Whenever the user changes the value of the <b>ttk::matchbox</b> widget, the command specified via the <b>-matchcommand</b> option is invoked with one additional argument; the current value of the widget. The command is expected to return a list of possible completions. These will be presented to the user via the second drop-down list of the widget. If the command returns an empty list, the drop-down list will not be displayed.</p>
<p>Note: The match command is not invoked when the user selects an entry from the main drop-down list.</p> <h2>DEFAULT BINDINGS</h2>
<p>The <b>ttk::matchbox</b> has one additional key binding, Control-u, that also erases all text in the <b>ttk::matchbox</b>.</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2017 Schelte Bron
</pre>
