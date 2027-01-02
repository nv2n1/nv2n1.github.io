---
title: "Geo::OSM::Tiles(3)"
name: "geo-osm-tiles"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-osm-tiles/"
description: "Geo::OSM::Tiles – Calculate tile numbers for OpenStreetMap"
---

<p>Geo::OSM::Tiles – Calculate tile numbers for OpenStreetMap</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::OSM::Tiles qw( :all );
  $zoom = 13;
  $lat = 49.60055;
  $lon = 11.01296;
  $tilex = lon2tilex($lon, $zoom);
  $tiley = lat2tiley($lat, $zoom);
  $path = tile2path($tilex, $tiley, $zoom);
  $tileurl = "http://tile.openstreetmap.org/$path";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for calculating the path to a map tile at OpenStreetMap out of geographic coordinates. The path of a tile at OSM has the form &quot;$zoom/$tilex/$tiley.png&quot;. The numbering scheme is documented in the OSM wiki, see the link below.</p> <h3>&quot;lon2tilex($lon, $zoom)&quot;</h3>
<p>Returns $tilex for the tile at longitude $lon and zoom level $zoom. The longitude must be in the range &quot;-180.0 &lt;= $lon &lt; 180.0&quot;. The zoom level must be a non-negative integer.</p> <h3>&quot;lat2tiley($lat, $zoom)&quot;</h3>
<p>Returns $tiley for the tile at latitude $lat and zoom level $zoom. The latitude must be in the range &quot;-85.0511 &lt;= $lat &lt;= 85.0511&quot;. The zoom level must be a non-negative integer.</p> <h3>&quot;tile2path($tilex, $tiley, $zoom)&quot;</h3>
<p>Composes the path to the tile at $tilex, $tiley, and $zoom at the OSM server. $tilex and $tiley must be integers in the range &quot;0..2**$zoom-1&quot;. The supported range of zoom levels depends on the tile server. The maximum zoom for the Osmarender layer is 17, it is 18 for the Mapnik layer.</p> <h3>&quot;checklonrange($lonmin, $lonmax)&quot;</h3>
<p>Checks whether $lonmin and $lonmax are within the allowed range of the longitude argument to &quot;lon2tilex&quot;. Returns &quot;($lonmin, $lonmax)&quot; unchanged if they are ok or corrected values if not.</p> <h3>&quot;checklatrange($latmin, $latmax)&quot;</h3>
<p>Checks whether $latmin and $latmax are within the allowed range of the latitude argument to &quot;lat2tiley&quot;. Returns &quot;($latmin, $latmax)&quot; unchanged if they are ok or corrected values if not.</p> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Slippy_map_tilenames&gt;</p> <h2>AUTHOR</h2>
<p>Rolf Krahl &lt;rotkraut@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2008-2010 by Rolf Krahl</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
