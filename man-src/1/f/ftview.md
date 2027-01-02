---
title: "ftview(1)"
name: "ftview"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftview/"
description: "ftview – simple glyph viewer"
---

<p>ftview – simple glyph viewer</p> <h2>SYNOPSIS</h2>
<pre><code>ftview [options] [pt] font ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ftview</b> displays all glyphs of a font, allowing changes of various rendering and hinting parameters interactively.</p>
<dl> 
<dt><b>pt</b></dt> 
<dd>The point size for the given resolution. If resolution is 72dpi, this directly gives the ppem value (pixels per EM).</dd> 
<dt><b>font</b></dt> 
<dd>The font file(s) to display. For Type 1 font files, ftview also tries to attach the corresponding metrics file (with extension `.afm' or `.pfm').</dd>
</dl>
<p>This program is part of the FreeType demos package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> W</i><b>x</b><i>H</i><b>[x</b><i>D]</i></dt> 
<dd>Set the window width to <i>W</i> px, the height to <i>H</i> px, and optionally the depth to <i>D</i> bpp (default: 640x480x24).</dd> 
<dt><b>-r</b><i> r</i></dt> 
<dd>Use resolution <i>r</i> dpi (default: 72dpi).</dd> 
<dt><b>-f</b><i> index</i></dt> 
<dd>Specify first index to display (default: 0).</dd> 
<dt><b>-e</b><i> enc</i></dt> 
<dd>Specify encoding tag (default: no encoding). Common values: <b>unic</b> (Unicode), <b>symb</b> (symbol), <b>ADOB</b> (Adobe standard), <b>ADBC</b> (Adobe custom), or a numeric charmap index.</dd> 
<dt><b>-m</b><i> text</i></dt> 
<dd>Use <i>text</i> for rendering.</dd> 
<dt><b>-l</b><i> mode</i></dt> 
<dd>Set start-up rendering mode (0 &lt;= <i>mode</i> &lt;= 6). This corresponds to the keystrokes 'A' to 'G' within the program.</dd> 
<dt><b>-L</b><i> W1</i><b>,</b><i>W2</i><b>,</b><i>W3</i><b>,</b><i>W4</i><b>,</b><i>W5</i></dt> 
 
<dt><b>-L</b><i> Rx</i><b>,</b><i>Ry</i><b>,</b><i>Gx</i><b>,</b><i>Gy</i><b>,</b><i>Bx</i><b>,</b><i>By</i></dt> 
<dd>Depending on the implemented subpixel rendering method and the number of provided arguments, set either five LCD filter weights or six subpixel coordinates (as specified in functions <b>FT_Library_SetLcdFilterWeights</b> or <b>FT_Library_SetLcdGeometry</b> respectively).</dd> 
<dt><b>-k</b><i> keys</i></dt> 
<dd>Emulate sequence of keystrokes upon start-up. If the keystrokes contain 'q', the program operates in batch mode. Function keys F<i>x</i> are mapped to character codes 0xF<i>x</i>; as an example, <b>-k $'\xF3q'</b> is function key 'F3' followed by character 'q'.</dd> 
<dt><b>-p</b></dt> 
<dd>Preload file in memory to simulate memory-mapping.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd>
</dl>
