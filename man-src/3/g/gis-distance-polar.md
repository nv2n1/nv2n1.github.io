---
title: "GIS::Distance::Polar(3)"
name: "gis-distance-polar"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance-polar/"
description: "GIS::Distance::Polar – Polar coordinate flat-earth distance calculations."
---

<p>GIS::Distance::Polar – Polar coordinate flat-earth distance calculations.</p> <h2>DESCRIPTION</h2>
<p>Supposedly this is a formula to better calculate distances at the poles.</p>
<p>While implemented, this formula has not been tested much. If you use it PLEASE share your results with the author. I've tested the results of this formula versus GIS::Distance::Vincenty and it appears that this formula is broken (or the implementation is) as you can see in &quot;t/polar.t&quot;.</p>
<p>A faster (XS) version of this formula is available as GIS::Distance::Fast::Polar.</p>
<p>Normally this module is not used directly. Instead GIS::Distance is used which in turn interfaces with the various formula classes.</p> <h2>FORMULA</h2>
<pre>    a = pi/2 - lat1
    b = pi/2 - lat2
    c = sqrt( a^2 + b^2 - 2 * a * b * cos(lon2 - lon1) )
    d = R * c
</pre> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GIS::Distance.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GIS::Distance.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GIS::Distance.</p>
