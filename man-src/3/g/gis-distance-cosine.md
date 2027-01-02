---
title: "GIS::Distance::Cosine(3)"
name: "gis-distance-cosine"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance-cosine/"
description: "GIS::Distance::Cosine – Spherical law of cosines distance calculations."
---

<p>GIS::Distance::Cosine – Spherical law of cosines distance calculations.</p> <h2>DESCRIPTION</h2>
<p>Although this formula is mathematically exact, it is unreliable for small distances. See GIS::Distance::MathTrig for related details.</p>
<p>A faster (XS) version of this formula is available as GIS::Distance::Fast::Cosine.</p>
<p>Normally this module is not used directly. Instead GIS::Distance is used which in turn interfaces with the various formula classes.</p> <h2>FORMULA</h2>
<pre>    a = sin(lat1) * sin(lat2)
    b = cos(lat1) * cos(lat2) * cos(lon2 - lon1)
    c = arccos(a + b)
    d = R * c
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&lt;https://en.wikipedia.org/wiki/Spherical_law_of_cosines&gt;</dd>
</dl> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GIS::Distance.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GIS::Distance.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GIS::Distance.</p>
