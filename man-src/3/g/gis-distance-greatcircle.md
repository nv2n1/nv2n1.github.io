---
title: "GIS::Distance::GreatCircle(3)"
name: "gis-distance-greatcircle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance-greatcircle/"
description: "GIS::Distance::GreatCircle – Great circle distance calculations."
---

<p>GIS::Distance::GreatCircle – Great circle distance calculations.</p> <h2>DESCRIPTION</h2>
<p>A true Great Circle Distance calculation. This was created because the GIS::Distance::MathTrig formula uses Math::Trig's &quot;great_circle_distance()&quot; which doesn't actually appear to use the actual Great Circle Distance formula (more likely Cosine).</p>
<p>A faster (XS) version of this formula is available as GIS::Distance::Fast::GreatCircle.</p>
<p>Normally this module is not used directly. Instead GIS::Distance is used which in turn interfaces with the various formula classes.</p> <h2>FORMULA</h2>
<pre>    c = 2 * asin( sqrt(
        ( sin(( lat1 - lat2 )/2) )**2 + 
        cos( lat1 ) * cos( lat2 ) * 
        ( sin(( lon1 - lon2 )/2) )**2
    ) )
</pre> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GIS::Distance.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GIS::Distance.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GIS::Distance.</p>
