---
title: "GIS::Distance::Haversine(3)"
name: "gis-distance-haversine"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance-haversine/"
description: "GIS::Distance::Haversine – Exact spherical distance calculations."
---

<p>GIS::Distance::Haversine – Exact spherical distance calculations.</p> <h2>DESCRIPTION</h2>
<p>This is the default distance calculation for GIS::Distance as it keeps a good balance between speed and accuracy.</p>
<p>A faster (XS) version of this formula is available as GIS::Distance::Fast::Haversine.</p>
<p>Normally this module is not used directly. Instead GIS::Distance is used which in turn interfaces with the various formula classes.</p> <h2>FORMULA</h2>
<pre>    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = (sin(dlat/2))^2 + cos(lat1) * cos(lat2) * (sin(dlon/2))^2
    c = 2 * atan2( sqrt(a), sqrt(1-a) )
    d = R * c
</pre> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://mathforum.org/library/drmath/view/51879.html&gt;</li> <li>&lt;http://www.faqs.org/faqs/geography/infosystems-faq/&gt;</li>
</ul> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GIS::Distance.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GIS::Distance.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GIS::Distance.</p>
