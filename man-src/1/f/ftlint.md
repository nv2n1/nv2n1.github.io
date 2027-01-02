---
title: "ftlint(1)"
name: "ftlint"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftlint/"
description: "ftlint – simple font tester"
---

<p>ftlint – simple font tester</p> <h2>SYNOPSIS</h2>
<pre><code>ftlint [options] ppem font...</code></pre><h2>DESCRIPTION</h2>
<p><b>ftlint</b> opens the given font(s), loads and renders glyphs at the given ppem value. The shape complexity of outline glyphs are examined based on their taxicab perimeters: the higher the number, the more complex the shape. For successfully rendered glyphs, it calculates the bitmap MD5 checksum for regression testing as well as horizontal (X) and vertical (Y) acutances for quality assessment. The acutance is equal to 2.0 for monochrome bitmap fonts and approaches this value for hinted anti-aliased fonts.</p>
<dl> 
<dt><b>ppem</b></dt> 
<dd>Size in pixels per EM.</dd> 
<dt><b>font</b></dt> 
<dd>The font file(s) to test.</dd>
</dl>
<p>This program is part of the FreeType demos package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> L</i></dt> 
<dd>Use <b>hexadecimal</b> (not decimal) number <i>L</i> defined by <b>FT_LOAD_XXX</b> flags (default is 0).</dd> 
<dt><b>-r</b><i> N</i></dt> 
<dd>Set render mode to <i>N</i>:</dd>
</dl> <table> <tr> <td style="text-align: right;"><b>0</b></td> <td>normal</td> </tr> <tr> <td style="text-align: right;"><b>1</b></td> <td>light</td> </tr> <tr> <td style="text-align: right;"><b>2</b></td> <td>mono</td> </tr> <tr> <td style="text-align: right;"><b>3</b></td> <td>horizontal LCD</td> </tr> <tr> <td style="text-align: right;"><b>4</b></td> <td>vertical LCD</td> </tr>
</table> <dl> 
 
<dd>which corresponds to the values of the <b>FT_RENDER_MODE_XXX</b> enumeration (default is 0).</dd>
</dl>
<dl> 
<dt><b>-i</b><i> I-J</i></dt> 
<dd>Range of glyph indices to use (default: all).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode without the rendering analysis.</dd>
</dl>
