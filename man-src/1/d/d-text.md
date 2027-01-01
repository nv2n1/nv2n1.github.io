---
title: "d.text(1)"
name: "d-text"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-text/"
description: "d.text – Draws text in the active display frame on the graphics monitor using the current font."
---

<p><i></i><b>d.text</b> - Draws text in the active display frame on the graphics monitor using the current font.</p> <h2>KEYWORDS</h2>
<p>display, cartography</p> <h2>SYNOPSIS</h2>
<p>d.text d.text --help d.text [-pgbrs] [text=string] [input=name] [color=name] [bgcolor=name] [rotation=float] [linespacing=float] [at=x,y] [line=integer] [align=string] [font=string] [size=float] [path=name] [charset=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Screen position in pixels ([0,0] is top left)</dd> 
<dt><b>-g</b></dt> 
<dd>Screen position in geographic coordinates</dd> 
<dt><b>-b</b></dt> 
<dd>Use bold text</dd> 
<dt><b>-r</b></dt> 
<dd>Use radians instead of degrees for rotation</dd> 
<dt><b>-s</b></dt> 
<dd>Font size is height in pixels</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>text</b>=<i>string</i></dt> 
<dd>Text to display</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Input file</dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Text color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>gray</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Text background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>rotation</b>=<i>float</i></dt> 
<dd>Rotation angle in degrees (counter-clockwise) <br/> Default: <i>0</i></dd> 
<dt><b>linespacing</b>=<i>float</i></dt> 
<dd>Line spacing <br/> Default: <i>1.25</i></dd> 
<dt><b>at</b>=<i>x,y</i></dt> 
<dd>Screen position at which text will begin to be drawn (percentage, [0,0] is lower left)</dd> 
<dt><b>line</b>=<i>integer</i></dt> 
<dd>The screen line number on which text will begin to be drawn <br/> Options: <i>1-1000</i></dd> 
<dt><b>align</b>=<i>string</i></dt> 
<dd>Text alignment <br/> Options: <i>ll, lc, lr, cl, cc, cr, ul, uc, ur</i> <br/> Default: <i>ll</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font name</dd> 
<dt><b>size</b>=<i>float</i></dt> 
<dd>Height of letters in percentage of available frame height <br/> Options: <i>0-100</i> <br/> Default: <i>5</i></dd> 
<dt><b>path</b>=<i>name</i></dt> 
<dd>Path to font file</dd> 
<dt><b>charset</b>=<i>string</i></dt> 
<dd>Text encoding (only applicable to TrueType fonts)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.text</i> draws text in the active display frame on the graphics monitor. Text can be provided through standard input or redirected from a file (using the UNIX redirection mechanism). In addition to the options provided on the command line, colors, text size, font type, rotation angle, and boldness can be adjusted with commands in the standard input (i.e., if the user invokes <i>d.text</i> without options on the command line, and then assigns values to these options on lines within the standard input).</p> <h3>Commands:</h3>
<dl> 
<dt><b>.C</b> <i>color</i> </dt> 
<dd>(where <i>color</i> is one of the available colors) causes text appearing on subsequent lines to be drawn in that color.</dd> 
<dt><b>.G</b> <i>color</i> </dt> 
<dd>(where <i>color</i> is one of the available colors) causes the background of text appearing on subsequent lines to be drawn in that color.</dd> 
<dt><b>.S </b> <i>size</i> </dt> 
<dd>(where <i>size</i> is a percentage within the range 0 to 100) adjusts text size. Note that a size of 10 would allow 10 lines to be drawn in the active display frame, 5 would allow the drawing of 20 lines, and 50 would allow the drawing of 2 lines.</dd> 
<dt><b>.F</b> <i>font</i> </dt> 
<dd>(where <i>font</i> is one of the fonts known by the GRASS program <i>d.font</i>) manipulates the font type. Available fonts are listed in the GRASS manual entry for <i>d.font</i>. The default font type used (if unspecified by the user) is <i>romans</i>.</dd> 
<dt><b>.R </b> <i>rotation</i> </dt> 
<dd>(where <i>rotation</i> is an angle in degrees, counter-clockwise) to rotate the text.</dd> 
<dt><b>.B 1</b> </dt> 
<dd>stipulates that following text be printed in <b>bold</b>. This command means <i>bold on</i>.</dd> 
<dt><b>.B 0</b> </dt> 
<dd>turns <i>bold off</i> of all text appearing on lines beneath it. (<i>Bold off</i> is used by default, if unspecified by the user.)</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following command will print the short phrase &quot;This is a test of d.text&quot; in the active display frame using the color yellow, in bold, and using 4/100’ths (4%) of the active frame’s vertical space per line:</p>

<pre>d.text text=&quot;This is a test of d.text&quot; color=yellow bgcolor=gray size=4
</pre><p><br/>
<i>Displayed Text</i></p><h2>NOTES</h2>
<p>Note that the GRASS command <i>d.title</i> creates map TITLEs in a format suitable for input to <i>d.text</i>.</p>
<p><i>d.text</i> needs escape sequences that can be used within lines to change colors, boldness, and perhaps size.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.font,</i> <i>d.title,</i> <i>d.labels</i> <i></i></p> <h2>AUTHORS</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p>
<p>Updates by Huidae Cho</p> <h2>SOURCE CODE</h2>
<p>Available at: d.text source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
