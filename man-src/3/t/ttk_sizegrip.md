---
title: "ttk_sizegrip(3)"
name: "ttk_sizegrip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_sizegrip/"
description: "ttk::sizegrip – Bottom-right corner resize widget"
---

<p>ttk::sizegrip – Bottom-right corner resize widget</p> <h2>SYNOPSIS</h2>
<p>ttk::sizegrip pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::sizegrip</b> widget (also known as a <i>grow box</i>) allows the user to resize the containing toplevel window by pressing and dragging the grip.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor</b>
<b>-style	-takefocus</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET COMMAND</h2>
<p>Sizegrip widgets support the standard <b>cget</b>, <b>configure</b>, <b>identify</b>, <b>instate</b>, and <b>state</b> methods. No other widget methods are used.</p> <h2>PLATFORM-SPECIFIC NOTES</h2>
<p>On macOS, toplevel windows automatically include a built-in size grip by default. Adding a <b>ttk::sizegrip</b> there is harmless, since the built-in grip will just mask the widget.</p> <h2>EXAMPLES</h2>
<p>Using pack:</p> <pre>pack [ttk::frame $top.statusbar] -side bottom -fill x
pack [<b>ttk::sizegrip</b> $top.statusbar.grip] -side right -anchor se</pre> <p>Using grid:</p> <pre>grid [<b>ttk::sizegrip</b> $top.statusbar.grip] \
    -row $lastRow -column $lastColumn -sticky se
# ... optional: add vertical scrollbar in $lastColumn,
# ... optional: add horizontal scrollbar in $lastRow</pre> <h2>BUGS</h2>
<p>If the containing toplevel's position was specified relative to the right or bottom of the screen (e.g., “<b>wm geometry ... </b><i>w</i><b>x</b><i>h</i><b>-</b><i>x</i><b>-</b><i>y</i>” instead of “<b>wm geometry ... </b><i>w</i><b>x</b><i>h</i><b>+</b><i>x</i><b>+</b><i>y</i>”), the sizegrip widget will not resize the window.</p>
<p><b>ttk::sizegrip</b> widgets only support “southeast” resizing.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::sizegrip</b> is <b>TSizegrip</b>.</p>
<p><b>TSizegrip</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk)</p> <h2>KEYWORDS</h2>
<p>widget, sizegrip, grow box</p>
