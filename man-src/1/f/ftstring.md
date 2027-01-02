---
title: "ftstring(1)"
name: "ftstring"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftstring/"
description: "ftstring – string viewer"
---

<p>ftstring – string viewer</p> <h2>SYNOPSIS</h2>
<pre><code>ftstring [options] [pt] font ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ftstring</b> displays a text string with the given font, allowing to change various rendering and display options interactively.</p>
<dl> 
<dt><b>pt</b></dt> 
<dd>The point size for the given resolution. If resolution is 72dpi, this directly gives the ppem value (pixels per EM).</dd> 
<dt><b>font</b></dt> 
<dd>The font file(s) to display. For Type 1 font files, <b>ftstring</b> also tries to attach the corresponding metrics file (with extension `.afm' or `.pfm').</dd>
</dl>
<p>Besides the string, <b>ftstring</b> also displays two stress test patterns sensitive to rendering flaws, such as incorrect gamma settings. Alternative text-carpeting and waterfall views are also available. This program is part of the FreeType demos package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> W</i><b>x</b><i>H</i><b>[x</b><i>D]</i></dt> 
<dd>Set the window width to <i>W</i> px, the height to <i>H</i> px, and optionally the depth to <i>D</i> bpp (default: 640x480x24).</dd> 
<dt><b>-r</b><i> r</i></dt> 
<dd>Use resolution <i>r</i> dpi (default: 72dpi).</dd> 
<dt><b>-e</b><i> enc</i></dt> 
<dd>Specify encoding tag (default: no encoding). Common values: <b>unic</b> (Unicode), <b>symb</b> (symbol), <b>ADOB</b> (Adobe standard), <b>ADBC</b> (Adobe custom), or a numeric charmap index.</dd> 
<dt><b>-m</b><i> text</i></dt> 
<dd>Use <i>text</i> for rendering.</dd> 
<dt><b>-k</b><i> keys</i></dt> 
<dd>Emulate sequence of keystrokes upon start-up. If the keystrokes contain 'q', the program operates in batch mode. Function keys F<i>x</i> are mapped to character codes 0xF<i>x</i>; as an example, <b>-k $'\xF3q'</b> is function key 'F3' followed by character 'q'.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd>
</dl>
