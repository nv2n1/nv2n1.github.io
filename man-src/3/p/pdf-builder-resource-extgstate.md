---
title: "PDF::Builder::Resource::ExtGState(3)"
name: "pdf-builder-resource-extgstate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-extgstate/"
description: "PDF::Builder::Resource::ExtGState – Graphics state dictionary support"
---

<p>PDF::Builder::Resource::ExtGState – Graphics state dictionary support</p>
<p>Inherits from PDF::Builder::Resource</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $egs = PDF::Builder::Resource::ExtGState-&gt;new(@parameters)
</pre>

<p>Returns a new extgstate object (called from $pdf-&gt;<b>egstate()</b>).</p> <h3>strokeadjust</h3>
<pre>    $egs-&gt;strokeadjust($boolean)
</pre>

<p>(No information)</p> <h3>strokeoverprint</h3>
<pre>    $egs-&gt;strokeoverprint($boolean)
</pre>

<p>(No information)</p> <h3>filloverprint</h3>
<pre>    $egs-&gt;filloverprint($boolean)
</pre>

<p>(No information)</p> <h3>overprintmode</h3>
<pre>    $egs-&gt;overprintmode($num)
</pre>

<p>(No information)</p> <h3>blackgeneration</h3>
<pre>    $egs-&gt;blackgeneration($obj)
</pre>

<p>(No information)</p> <h3>blackgeneration2</h3>
<pre>    $egs-&gt;blackgeneration2($obj)
</pre>

<p>(No information)</p> <h3>undercolorremoval</h3>
<pre>    $egs-&gt;undercolorremoval($obj)
</pre>

<p>(No information)</p> <h3>undercolorremoval2</h3>
<pre>    $egs-&gt;undercolorremoval2($obj)
</pre>

<p>(No information)</p> <h3>transfer</h3>
<pre>    $egs-&gt;transfer($obj)
</pre>

<p>(No information)</p> <h3>transfer2</h3>
<pre>    $egs-&gt;transfer2($obj)
</pre>

<p>(No information)</p> <h3>halftone</h3>
<pre>    $egs-&gt;halftone($obj)
</pre>

<p>(No information)</p> <h3>halftonephase</h3>
<pre>    $egs-&gt;halftonephase($obj)
</pre>

<p>(No information)</p> <h3>smoothness</h3>
<pre>    $egs-&gt;smoothness($num)
</pre>

<p>(No information)</p> <h3>font</h3>
<pre>    $egs-&gt;font($font, $size)
</pre>

<p>(No information)</p> <h3>linewidth</h3>
<pre>    $egs-&gt;linewidth($size)
</pre>

<p>(No information)</p> <h3>linecap</h3>
<pre>    $egs-&gt;linecap($cap)
</pre>

<p>(No information)</p> <h3>linejoin</h3>
<pre>    $egs-&gt;linejoin($join)
</pre>

<p>(No information)</p> <h3>miterlimit</h3>
<pre>    $egs-&gt;miterlimit($limit)
</pre>

<p>(No information)</p> <h3>dash</h3>
<pre>    $egs-&gt;dash(@dash)
</pre>

<p>(No information)</p> <h3>flatness</h3>
<pre>    $egs-&gt;flatness($flat)
</pre>

<p>(No information)</p> <h3>renderingintent</h3>
<pre>    $egs-&gt;renderingintent($intentName)
</pre>

<p>(No information)</p> <h3>strokealpha</h3>
<pre>    $egs-&gt;strokealpha($alpha)
</pre>

<p>The current stroking alpha constant, specifying the constant shape or constant opacity value to be used for stroking operations in the transparent imaging model.</p> <h3>fillalpha</h3>
<pre>    $egs-&gt;fillalpha($alpha)
</pre>

<p>Same as strokealpha, but for nonstroking (fill) operations.</p> <h3>blendmode</h3>
<pre>    $egs-&gt;blendmode($blendname)
    $egs-&gt;blendmode($blendfunctionobj)
</pre>

<p>The current blend mode to be used in the transparent imaging model.</p> <h3>alphaisshape</h3>
<pre>    $egs-&gt;alphaisshape($boolean)
</pre>

<p>The alpha source flag (alpha is shape), specifying whether the current soft mask and alpha constant are to be interpreted as shape values (<i>true</i>) or opacity values (<i>false</i>).</p> <h3>textknockout</h3>
<pre>    $egs-&gt;textknockout($boolean)
</pre>

<p>The text knockout flag, which determines the behavior of overlapping glyphs within a text object in the transparent imaging model.</p> <h3>transparency</h3>
<pre>    $egs-&gt;transparency($t)
</pre>

<p>The graphics transparency, with 0 being fully opaque and 1 being fully transparent. This is a convenience method, setting proper values for &quot;strokealpha&quot; and &quot;fillalpha&quot;.</p> <h3>opacity</h3>
<pre>    $egs-&gt;opacity($op)
</pre>

<p>The graphics opacity, with 1 being fully opaque and 0 being fully transparent. This is a convenience method, setting proper values for &quot;strokealpha&quot; and &quot;fillalpha&quot;.</p>
