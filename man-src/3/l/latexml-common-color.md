---
title: "LaTeXML::Common::Color(3)"
name: "latexml-common-color"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-color/"
description: "\"LaTeXML::Common::Color\" – abstract class representating colors using various color models; extends LaTeXML::Common::Object."
---

<p>&quot;LaTeXML::Common::Color&quot; – abstract class representating colors using various color models; extends LaTeXML::Common::Object.</p> <h3>Exported functions</h3>
<dl> 
<dt>&quot;$color = Color($model,@components);&quot;</dt> 
<dd>Creates a Color object using the given color model, and with the given components. The core color models are &quot;rgb&quot;, &quot;hsv&quot;, &quot;cmy&quot;, &quot;cmyk&quot; and &quot;gray&quot;. The components of colors using core color models are between 0 and 1 (inclusive)</dd> 
<dt>&quot;Black&quot;, &quot;White&quot;</dt> 
<dd>Constant color objects representing black and white, respectively.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;$model = $color-&gt;model;&quot;</dt> 
<dd>Return the name of the color model.</dd> 
<dt>&quot;@components = $color-&gt;components;&quot;</dt> 
<dd>Return the components of the color.</dd> 
<dt>&quot;$other = $color-&gt;convert($tomodel);&quot;</dt> 
<dd>Converts the color to another color model.</dd> 
<dt>&quot;$string = $color-&gt;toString;&quot;</dt> 
<dd>Returns a printed representation of the color.</dd> 
<dt>&quot;$hex = $color-&gt;toHex;&quot;</dt> 
<dd>Returns a string representing the color as RGB in hexadecimal (6 digits).</dd> 
<dt>&quot;$other = $color-&gt;toCore();&quot;</dt> 
<dd>Converts the color to one of the core colors.</dd> 
<dt>&quot;$complement = $color-&gt;complement();&quot;</dt> 
<dd>Returns the complement color (works for colors in &quot;rgb&quot;, &quot;cmy&quot; and &quot;gray&quot; color models).</dd> 
<dt>&quot;$new = $color-&gt;mix($other,$fraction);&quot;</dt> 
<dd>Returns a new color which results from mixing a $fraction of $color with &quot;(1-$fraction)&quot; of color $other.</dd> 
<dt>&quot;$new = $color-&gt;add($other);&quot;</dt> 
<dd>Returns a new color made by adding the components of the two colors.</dd> 
<dt>&quot;$new = $color-&gt;scale($m);&quot;</dt> 
<dd>Returns a new color made by mulitiplying the components by $n.</dd> 
<dt>&quot;$new = $color-&gt;multiply(@m);&quot;</dt> 
<dd>Returns a new color made by mulitiplying the components by the corresponding component from @n.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Supported color models: LaTeXML::Common::Color::rgb, LaTeXML::Common::Color::hsb, LaTeXML::Common::Color::cmy, LaTeXML::Common::Color::cmyk, LaTeXML::Common::Color::gray and LaTeXML::Common::Color::Derived.</p> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
