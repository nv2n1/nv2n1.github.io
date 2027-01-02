---
title: "Imager::Font::FreeType2(3)"
name: "imager-font-freetype2"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-font-freetype2/"
description: "Imager::Font::FreeType2 – Imager::Font creates a Imager::Font::FreeType2 object when asked to."
---

<pre>  Imager::Font::FreeType2 - low-level functions for FreeType2 text output
</pre> <h2>DESCRIPTION</h2>
<p>Imager::Font creates a Imager::Font::FreeType2 object when asked to.</p>
<p>See Imager::Font to see how to use this type.</p>
<p>This class provides low-level functions that require the caller to perform data validation.</p>
<p>This driver supports:</p>
<dl> 
<dt><b>transform()</b></dt> 
 
<dt><b>dpi()</b></dt> 
 
<dt><b>draw()</b></dt> 
<dd>The following parameters:</dd>
</dl> <ul> <li>&quot;utf8&quot;</li> <li>&quot;vlayout&quot;</li> <li>&quot;sizew&quot;</li>
</ul>  <h3>Special behaviors</h3>
<p>If you call <b>transform()</b> to set a transformation matrix, hinting will be switched off. This prevents sudden jumps in the size of the text caused by the hinting when the transformation is the identity matrix. If for some reason you want hinting enabled, use $font-&gt;hinting(hinting=&gt;1) to re-enable hinting. This will need to be called after <i>each</i> call to <b>transform()</b>.</p> <h2>AUTHOR</h2>
<p>Addi, Tony</p>
