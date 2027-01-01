---
title: "function::ansi_set_color(3)"
name: "function-ansi_set_color"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ansi_set_color/"
description: "function::ansi_set_color – Set the ansi Select Graphic Rendition mode."
---

<p>function::ansi_set_color – Set the ansi Select Graphic Rendition mode.</p> <h2>SYNOPSIS</h2>
<pre><code>1) ansi_set_color(fg:long)
2) ansi_set_color(fg:long,bg:long)
3) ansi_set_color(fg:long,bg:long,attr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>fg</i></p>
<p>Foreground color to set.</p>
<p><i>bg</i></p>
<p>Background color to set.</p>
<p><i>attr</i></p>
<p>Color attribute to set.</p> <h2>DESCRIPTION</h2>
<p>1) Sends ansi code for Select Graphic Rendition mode for the given forground color. Black (30), Blue (34), Green (32), Cyan (36), Red (31), Purple (35), Brown (33), Light Gray (37).</p>
<p>2) Sends ansi code for Select Graphic Rendition mode for the given forground color, Black (30), Blue (34), Green (32), Cyan (36), Red (31), Purple (35), Brown (33), Light Gray (37) and the given background color, Black (40), Red (41), Green (42), Yellow (43), Blue (44), Magenta (45), Cyan (46), White (47).</p>
<p>3) Sends ansi code for Select Graphic Rendition mode for the given forground color, Black (30), Blue (34), Green (32), Cyan (36), Red (31), Purple (35), Brown (33), Light Gray (37), the given background color, Black (40), Red (41), Green (42), Yellow (43), Blue (44), Magenta (45), Cyan (46), White (47) and the color attribute All attributes off (0), Intensity Bold (1), Underline Single (4), Blink Slow (5), Blink Rapid (6), Image Negative (7).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ansi</i>(3stap)</p>
