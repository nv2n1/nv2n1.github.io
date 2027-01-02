---
title: "slurp(1)"
name: "slurp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slurp/"
description: "slurp – select a region in a Wayland compositor"
---

<p>slurp – select a region in a Wayland compositor</p> <h2>SYNOPSIS</h2>
<pre><code>slurp [options...]</code></pre><h2>DESCRIPTION</h2>
<p>slurp is a command-line utility to select a region from Wayland compositors which support the layer-shell protocol. It lets the user hold the pointer to select, or click to cancel the selection.</p>
<p>If the standard input is not a TTY or the -r option is used, slurp will read a list of predefined rectangles for quick selection. Each line must be in the form &quot;&lt;x&gt;,&lt;y&gt; &lt;width&gt;x&lt;height&gt; [label]&quot;. The label is optional and can be any string that doesn't contain newlines. It can be accessed using the &quot;%l&quot; sequence in a format string.</p>
<p>If the <i>Esc</i> key is pressed, selection is cancelled. If the <i>Space</i> key is held, the selection is moved instead of being resized.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Show help message and quit.</p>
<p><b>-d</b></p>
<p>Display dimensions of selection.</p>
<p><b>-b</b> <i>color</i></p>
<p>Set background color. See <b>COLORS</b> for more detail.</p>
<p><b>-c</b> <i>color</i></p>
<p>Set border color. See <b>COLORS</b> for more detail.</p>
<p><b>-s</b> <i>color</i></p>
<p>Set selection color. See <b>COLORS</b> for more detail.</p>
<p><b>-B</b> <i>color</i></p>
<p>Set color for highlighting predefined rectangles from standard input when not selected.</p>
<p><b>-F</b> <i>font family</i></p>
<p>Set the font family name when displaying the dimensions box. Only useful when combined with the -d option. The available font family names guaranteed to work are the standard generic CSS2 options: serif, sans-serif, monospace, cursive and fantasy. It defaults to the sans-serif family name.</p>
<p><b>-w</b> <i>weight</i></p>
<p>Set border weight.</p>
<p><b>-f</b> <i>format</i></p>
<p>Set format. See <b>FORMAT</b> for more detail.</p>
<p><b>-p</b></p>
<p>Select a single pixel instead of a rectangle. This mode ignores any predefined rectangles read from the standard input.</p>
<p><b>-o</b></p>
<p>Add predefined rectangles for all outputs, as if provided on standard input. The label will be the name of the output.</p>
<p><b>-r</b></p>
<p>Require the user to select one of the predefined rectangles. These can come from standard input, if <b>-o</b> is used, the rectangles of all display outputs. This option conflicts with <b>-p</b>.</p>
<p><b>-a</b> <i>width</i>:<i>height</i></p>
<p>Force selections to have the given aspect ratio. This constraint is not applied to the predefined rectangles specified using <b>-o</b>.</p> <h2>COLORS</h2>
<p>Colors may be specified in #RRGGBB or #RRGGBBAA format. The # is optional.</p> <h2>FORMAT</h2>
<p>Interpreted sequences are:</p>
<p>%x	The x-coordinate of the selection</p>
<p>%y	The y-coordinate of the selection</p>
<p>%w	The width of the selection</p>
<p>%h	The height of the selection</p>
<p>%X	The x-coordinate of the selection with coordinates relative to the output</p>
<p>containing the top left corner.</p>
<p>%Y	The y-coordinate of the selection with coordinates relative to the output</p>
<p>containing the top left corner.</p>
<p>%W	The width of the selection cropped to the output containing the top left</p>
<p>corner.</p>
<p>%H	The height of the selection cropped to the output containing the top left</p>
<p>corner.</p>
<p>%l	Label included with region from stdin</p>
<p>%o	The name of the output containing the top left corner, or &quot;&lt;unknown&gt;&quot; if</p>
<p>not known</p>
<p>The default format is &quot;%x,%y %wx%h\n&quot;.</p> <h2>KEYBOARD CONTROLS</h2>
<p>The following keyboard actions can be used during selection:</p>
<p><b>Escape</b>	Cancel the selection and exit slurp</p>
<p><b>Space</b>	 If currently making a selection, while space is held down, move the entire selection rather than change the selection's size as you move the pointer.</p>
<p><b>Shift</b>	Experimental. If the <b>-a</b> option wasn't specified, then set the aspect ratio to 1:1 while shift is held down, releasing it restores the un-constrained aspect ratio. <b>Note:</b> This behavior may change in the future depending on feedback.</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open-source contributors. For more information about slurp development, see https://github.com/emersion/slurp.</p>
