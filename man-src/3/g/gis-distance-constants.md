---
title: "GIS::Distance::Constants(3)"
name: "gis-distance-constants"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gis-distance-constants/"
description: "GIS::Distance::Constants – Constants used by formula classes."
---

<p>GIS::Distance::Constants – Constants used by formula classes.</p> <h2>CONSTANTS</h2> <h3>$KILOMETER_RHO</h3>
<p>Number of kilometers around the equator of the earth.</p>
<p>6371.64</p> <h3>$DEG_RATIO</h3>
<p>Number of units in a single decimal degree (lat or lon) at the equator.</p>
<p>0.0174532925199433</p>
<p>This value is derived from:</p>

<pre>    $gis = GIS::Distance-&gt;new( 'Haversine' );
    $DEG_RATIO = $gis-&gt;distance( 10,0 =&gt; 11,0 )-&gt;km() / $KILOMETER_RHO;
</pre> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GIS::Distance.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GIS::Distance.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GIS::Distance.</p>
