---
title: "ftgrid(1)"
name: "ftgrid"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftgrid/"
description: "ftgrid – simple glyph grid viewer"
---

<p>ftgrid – simple glyph grid viewer</p> <h2>SYNOPSIS</h2>
<pre><code>ftgrid [options] [pt] font ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ftgrid</b> displays individual font glyphs magnified or reduced from a given size to fit the window. The glyph outlines are always shown as they appear before rasterization. The bitmap and the pixel grid are displayed when magnification permits it. It is possible to interactively change hinting and rendering options, thus visualizing the applied distortions to the outlines.</p>
<dl> 
<dt><b>pt</b></dt> 
<dd>The point size for the given resolution. By default at 72dpi, this directly gives the ppem value (pixels per EM).</dd> 
<dt><b>font</b></dt> 
<dd>The font file(s) to display. For Type 1 font files, <b>ftgrid</b> also tries to attach the corresponding metrics file (with extension `.afm' or `.pfm').</dd>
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
<dt><b>-m</b><i> char</i></dt> 
<dd>Specify character to display.</dd> 
<dt><b>-a</b><i> axis1</i><b>,</b><i>axis2</i><b>,</b><i>...</i></dt> 
<dd>For Multiple Master, GX, or OpenType variation fonts, specify design coordinates for each axis at start-up. This option implies option <b>-n</b>. Ignored for all other font formats.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't display named instances of variation fonts.</dd> 
<dt><b>-k</b><i> keys</i></dt> 
<dd>Emulate sequence of keystrokes upon start-up. If the keystrokes contain 'q', the program operates in batch mode. Function keys F<i>x</i> are mapped to character codes 0xF<i>x</i>; as an example, <b>-k $'\xF3q'</b> is function key 'F3' followed by character 'q'.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd>
</dl>
