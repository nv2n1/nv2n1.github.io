---
title: "entrybox(3)"
name: "entrybox"
section: "3"
letter: "e"
url: "/docs/linux/man/3-entrybox/"
description: "entrybox – editable text field widget with clear controls"
---

<p>entrybox – editable text field widget with clear controls</p> <h2>SYNOPSIS</h2>
<p>package require Tk 8.6.6</p><p>package require matchbox 1.0</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ttk::entrybox</b> widget is an extension of the regular ttk::entry widget. It can be used wherever a ttk::entry is currently used, without any other changes to the code.</p>
<p>The difference between the <b>ttk::entrybox</b> widget and the ttk::entry widget is in the interaction with the user. An empty <b>ttk::entrybox</b> looks just like a ttk::entry. However, when there is any text in the <b>ttk::entrybox</b>, an icon appears on the right-hand side of the widget. The user can click this icon to erase the text.</p> <h2>WIDGET COMMAND</h2>
<p>A <b>ttk::entrybox</b> widget supports the same subcommands as a ttk::entry. As a convenience, one additional subcommand is available:</p>
<dl> 
<dt><i>pathName</i> <b>set</b> <i>value</i></dt> 
<dd>Directly set the value of the <b>ttk::entrybox</b> to <i>value</i>, replacing any existing text.</dd>
</dl> <h2>DEFAULT BINDINGS</h2>
<p>The <b>ttk::entrybox</b> has one additional key binding, Control-u, that also erases all text in the <b>ttk::entrybox</b>.</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2017 Schelte Bron
</pre>
