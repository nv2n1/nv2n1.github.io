---
title: "PDF::API2::Resource::ExtGState(3)"
name: "pdf-api2-resource-extgstate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-extgstate/"
description: "PDF::API2::Resource::ExtGState – Graphics state dictionary support"
---

<p>PDF::API2::Resource::ExtGState – Graphics state dictionary support</p> <h2>METHODS</h2>
<dl> 
<dt>$egs = PDF::API2::Resource::ExtGState-&gt;new @parameters</dt> 
<dd>Returns a new extgstate object (called from $pdf-&gt;egstate).</dd> 
<dt>$egs-&gt;strokeadjust $boolean</dt> 
 
<dt>$egs-&gt;strokeoverprint $boolean</dt> 
 
<dt>$egs-&gt;filloverprint $boolean</dt> 
 
<dt>$egs-&gt;overprintmode $num</dt> 
 
<dt>$egs-&gt;blackgeneration $obj</dt> 
 
<dt>$egs-&gt;blackgeneration2 $obj</dt> 
 
<dt>$egs-&gt;undercolorremoval $obj</dt> 
 
<dt>$egs-&gt;undercolorremoval2 $obj</dt> 
 
<dt>$egs-&gt;transfer $obj</dt> 
 
<dt>$egs-&gt;transfer2 $obj</dt> 
 
<dt>$egs-&gt;halftone $obj</dt> 
 
<dt>$egs-&gt;halftonephase $obj</dt> 
 
<dt>$egs-&gt;smoothness $num</dt> 
 
<dt>$egs-&gt;font $font, $size</dt> 
 
<dt>$egs-&gt;linewidth $size</dt> 
 
<dt>$egs-&gt;linecap $cap</dt> 
 
<dt>$egs-&gt;linejoin $join</dt> 
 
<dt>$egs-&gt;miterlimit $limit</dt> 
 
<dt>$egs-&gt;dash @dash</dt> 
 
<dt>$egs-&gt;flatness $flat</dt> 
 
<dt>$egs-&gt;renderingintent $intentName</dt> 
 
<dt>$egs-&gt;strokealpha $alpha</dt> 
<dd>The current stroking alpha constant, specifying the constant shape or constant opacity value to be used for stroking operations in the transparent imaging model.</dd> 
<dt>$egs-&gt;fillalpha $alpha</dt> 
<dd>Same as strokealpha, but for nonstroking operations.</dd> 
<dt>$egs-&gt;blendmode $blendname</dt> 
 
<dt>$egs-&gt;blendmode $blendfunctionobj</dt> 
<dd>The current blend mode to be used in the transparent imaging model.</dd> 
<dt>$egs-&gt;alphaisshape $boolean</dt> 
<dd>The alpha source flag (alpha is shape), specifying whether the current soft mask and alpha constant are to be interpreted as shape values (true) or opacity values (false).</dd> 
<dt>$egs-&gt;textknockout $boolean</dt> 
<dd>The text knockout flag, which determines the behavior of overlapping glyphs within a text object in the transparent imaging model.</dd> 
<dt>$egs-&gt;transparency $t</dt> 
<dd>The graphics transparency, with 0 being fully opaque and 1 being fully transparent. This is a convenience method setting proper values for strokealpha and fillalpha.</dd> 
<dt>$egs-&gt;opacity $op</dt> 
<dd>The graphics opacity , with 1 being fully opaque and 0 being fully transparent. This is a convenience method setting proper values for strokealpha and fillalpha.</dd>
</dl>
