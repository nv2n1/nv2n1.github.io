---
title: "GIS::Distance::MathTrig(3)"
name: "gis-distance-mathtrig"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance-mathtrig/"
description: "GIS::Distance::MathTrig – Great cirlce distance calculations using Math::Trig."
---

<p>GIS::Distance::MathTrig – Great cirlce distance calculations using Math::Trig.</p> <h2>DESCRIPTION</h2>
<p>This formula uses Math::Trig's &quot;great_circle_distance()&quot; which at this time uses math almost exactly the same formula as the GIS::Distance::Cosine formula. And the Cosine formula is about 5% faster than this formula.</p>
<p>Normally this module is not used directly. Instead GIS::Distance is used which in turn interfaces with the various formula classes.</p> <h2>FORMULA</h2>
<pre>    lat0 = 90 degrees - phi0
    lat1 = 90 degrees - phi1
    d = R * arccos(cos(lat0) * cos(lat1) * cos(lon1 - lon01) + sin(lat0) * sin(lat1))
</pre>
<p>As stated in the Math::Trig documentation.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GIS::Distance.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GIS::Distance.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GIS::Distance.</p>
