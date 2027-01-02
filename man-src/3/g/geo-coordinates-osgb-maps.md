---
title: "Geo::Coordinates::OSGB::Maps(3)"
name: "geo-coordinates-osgb-maps"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-coordinates-osgb-maps/"
description: "Geo::Coordinates::OSGB::Maps – Data for OSGB Maps"
---

<p>Geo::Coordinates::OSGB::Maps – Data for OSGB Maps</p> <h2>VERSION</h2>
<p>V2.20</p> <h2>SUBROUTINES AND METHODS</h2>
<p>This module exports no functions, but just two hashes of data.</p> <h3>Hash %name_for_map_series</h3>
<p>The keys are the single letter codes used for each map series. The values are the descriptive names of each series. Currently we have:</p>

<pre>  A : OS Landranger
  B : OS Explorer
  C : OS One-Inch 7th series
  H : Harvey British Mountain Maps
  J : Harvey Superwalker
</pre> <h3>Hash %maps</h3>
<p>The keys are short identifiers for each sheet or inset. Where a map has more than one side, or includes insets then, there will be a separate entry for each side and inset.</p>
<p>The value for each key is another hash containing the following items</p>
<dl> 
<dt>bbox</dt> 
<dd>The bounding box of the sheet as a list of two pairs of coordinates (in metres from the grid origin)</dd> 
<dt>polygon</dt> 
<dd>A list of pairs of coordinates (in metres from grid origin) that define the corners of the sheet. The list starts at the SW corner (approximately, some do not have an obvious place to start), and works round anticlockwise. In all cases the last pair is the same as the first pair.</dd> 
<dt>area</dt> 
<dd>The calculated area of the sheet in square kilometres.</dd> 
<dt>series</dt> 
<dd>A single letter series identifier -- this will be one of the keys from the &quot;name_for_map_series&quot; hash.</dd> 
<dt>number</dt> 
<dd>The identifier for this map within the series, not including any suffix for a sheet or an inset. The two sides of a single map have the same number. The number is not always an integer - Outdoor Leisure maps are designated &quot;OL14&quot; etc. Those maps known by two numbers have a &quot;number&quot; consisting of both numbers divided by a &quot;/&quot;; such as &quot;418/OL60&quot; in the Explorer series.</dd> 
<dt>parent</dt> 
<dd>The key of the parent map for an inset. Main sheets of a map will have &quot;parent&quot; equal to their own key.</dd> 
<dt>title</dt> 
<dd>The title of the map. Different sheets and insets from the same map will have the same title.</dd>
</dl>
