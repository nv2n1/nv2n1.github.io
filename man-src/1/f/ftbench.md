---
title: "ftbench(1)"
name: "ftbench"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftbench/"
description: "ftbench – benchmark some common FreeType paths"
---

<p>ftbench – benchmark some common FreeType paths</p> <h2>SYNOPSIS</h2>
<pre><code>ftbench [options] fontname</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ftbench</b> tool measures performance of some common FreeType operations.</p>
<p>This program is part of the FreeType demos package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> axis1</i><b>,</b><i>axis2</i><b>,</b><i>...</i></dt> 
<dd>For Multiple Master, GX, or OpenType variation fonts, specify design coordinates for each axis at start-up. Ignored for all other font formats.</dd> 
<dt><b>-b</b><i> tests</i></dt> 
<dd>Perform chosen tests:</dd>
</dl> <table> <tr> <td style="text-align: right;"><b>a</b></td> <td>load glyphs (FT_Load_Glyph)</td> </tr> <tr> <td style="text-align: right;"><b>b</b></td> <td>load advance widths (FT_Get_Advances)</td> </tr> <tr> <td style="text-align: right;"><b>c</b></td> <td>render glyphs (FT_Render_Glyph)</td> </tr> <tr> <td style="text-align: right;"><b>d</b></td> <td>load glyphs (FT_Get_Glyph)</td> </tr> <tr> <td style="text-align: right;"><b>e</b></td> <td>get glyph indices (FT_Get_Char_Index)</td> </tr> <tr> <td style="text-align: right;"><b>f</b></td> <td>iterate CMap (FT_Get_{First,Next}_Char)</td> </tr> <tr> <td style="text-align: right;"><b>g</b></td> <td>open a new face (FT_New_Face or FT_New_Memory_Face)</td> </tr> <tr> <td style="text-align: right;"><b>h</b></td> <td>embolden glyphs (FT_GlyphSlot_Embolden)</td> </tr> <tr> <td style="text-align: right;"><b>i</b></td> <td>stroke glyphs (FT_Glyph_Stroke)</td> </tr> <tr> <td style="text-align: right;"><b>j</b></td> <td>get glyph bboxes (FT_Outline_Get_BBox)</td> </tr> <tr> <td style="text-align: right;"><b>k</b></td> <td>get glyph cboxes (FT_Glyph_Get_CBox)</td> </tr> <tr> <td style="text-align: right;"><b>l</b></td> <td>open a new face and load glyphs</td> </tr>
</table> <dl> 
 
<dd>(default is <b>abcdefghijkl</b>, this is, all tests).</dd> 
 
<dd>The number of used glyphs per test (within a single iteration) is given by option <b>-i</b>.</dd>
</dl>
<dl> 
<dt><b>-C</b></dt> 
<dd>Compare with cached version if available.</dd> 
<dt><b>-c</b><i> N</i></dt> 
<dd>Use at most <i>N</i> iterations for each test (0 means time limited).</dd> 
<dt><b>-e</b><i> E</i></dt> 
<dd>Use charmap with index <i>E</i> instead of the default unicode.</dd> 
<dt><b>-f</b><i> L</i></dt> 
<dd>Use <b>hexadecimal</b> (not decimal) number <i>L</i> as load flags (see the `<b>FT_LOAD_XXX</b>' macros in the FreeType reference).</dd> 
<dt><b>-H </b><i>name</i></dt> 
<dd>Using CFF hinting engine <i>name</i>. Available versions are depending on compilation options of FreeType; call <b>ftbench</b> without an argument to get the actual list.</dd> 
<dt><b>-I </b><i>ver</i></dt> 
<dd>Using TT interpreter version <i>ver</i>. Available versions are depending on compilation options of FreeType; call <b>ftbench</b> without an argument to get the actual list.</dd> 
<dt><b>-i</b><i> I-J</i></dt> 
<dd>Forward or reverse range of glyph indices to use (default is from 0 to the number of glyphs minus one).</dd> 
<dt><b>-m</b><i> M</i></dt> 
<dd>Set maximum cache size to <i>M</i> KiByte (default is 1024).</dd> 
<dt><b>-p</b></dt> 
<dd>Preload font file in memory (this is, testing <b>FT_New_Memory_Face</b> instead of <b>FT_New_Face</b>).</dd> 
<dt><b>-r</b><i> R</i></dt> 
<dd>Set render mode to <i>R</i>:</dd>
</dl> <table> <tr> <td style="text-align: right;"><b>0</b></td> <td>normal</td> </tr> <tr> <td style="text-align: right;"><b>1</b></td> <td>light</td> </tr> <tr> <td style="text-align: right;"><b>2</b></td> <td>mono</td> </tr> <tr> <td style="text-align: right;"><b>3</b></td> <td>horizontal LCD</td> </tr> <tr> <td style="text-align: right;"><b>4</b></td> <td>vertical LCD</td> </tr>
</table> <dl> 
 
<dd>(default is 0). This corresponds to the values of the `<b>FT_RENDER_MODE_XXX</b>' flags.</dd>
</dl>
<dl> 
<dt><b>-s</b><i> S</i></dt> 
<dd>Use <i>S</i> ppem as face size (default is 10ppem). If set to zero, don't call <b>FT_Set_Pixel_Sizes</b>. Use value 0 with option `<b>-f 1</b>' or something similar to load the glyphs unscaled, otherwise errors will show up.</dd> 
<dt><b>-t</b><i> T</i></dt> 
<dd>Use at most <i>T</i> seconds per test (default is 2).</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd>
</dl>
