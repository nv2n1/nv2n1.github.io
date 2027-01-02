---
title: "ftmulti(1)"
name: "ftmulti"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftmulti/"
description: "ftmulti – multiple masters font viewer"
---

<p>ftmulti – multiple masters font viewer</p> <h2>SYNOPSIS</h2>
<pre><code>ftmulti [options] [pt] font ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ftmulti</b> is an interactive viewer for variation fonts (Multiple Masters, GX, OpenType). Its main purpose is to interactively manipulate variation axes and scroll through named instances. It can also display static fonts.</p>
<dl> 
<dt><b>pt</b></dt> 
<dd>The point size for the given resolution. If resolution is 72dpi, this directly gives the ppem value (pixels per EM).</dd> 
<dt><b>font</b></dt> 
<dd>The font file(s) to display.</dd>
</dl>
<p>This program is part of the FreeType demos package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> W</i><b>x</b><i>H</i></dt> 
<dd>Set the window width to <i>W</i> px, the height to <i>H</i> px (default: 640 x 480).</dd> 
<dt><b>-r</b><i> r</i></dt> 
<dd>Use resolution <i>r</i> dpi (default: 72 dpi).</dd> 
<dt><b>-f</b><i> index</i></dt> 
<dd>Specify first glyph index to display.</dd> 
<dt><b>-e</b><i> encoding</i></dt> 
<dd>Specify encoding tag (default: no encoding). Common values: <b>unic</b> (Unicode), <b>symb</b> (symbol), <b>ADOB</b> (Adobe standard), <b>ADBC</b> (Adobe custom), or a numeric charmap index.</dd> 
<dt><b>-m</b><i> text</i></dt> 
<dd>Use <i>text</i> for rendering.</dd> 
<dt><b>-a</b><i> axis1</i><b>,</b><i>axis2</i><b>,</b><i>...</i></dt> 
<dd>Specify the design coordinates for each variation axis at start-up.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd>
</dl>
