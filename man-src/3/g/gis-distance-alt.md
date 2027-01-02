---
title: "GIS::Distance::ALT(3)"
name: "gis-distance-alt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance-alt/"
description: "GIS::Distance::ALT – Andoyer-Lambert-Thomas distance calculations."
---

<p>GIS::Distance::ALT – Andoyer-Lambert-Thomas distance calculations.</p> <h2>DESCRIPTION</h2>
<p>The ALT formula is intended as a much faster, but slightly less accurate, alternative of the GIS::Distance::Vincenty formula. This formulas is about 5x faster than Vincenty.</p>
<p>The code for this formula was taken from Geo::Distance::XS and modified to fit.</p>
<p>A faster (XS) version of this formula is available as GIS::Distance::Fast::ALT.</p>
<p>Normally this module is not used directly. Instead GIS::Distance is used which in turn interfaces with the various formula classes.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GIS::Distance.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GIS::Distance.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GIS::Distance.</p>
