---
title: "Geo::GoogleEarth::Pluggable::Plugin::Default(3)"
name: "geo-googleearth-pluggable-plugin-default"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-plugin-default/"
description: "Geo::GoogleEarth::Pluggable::Plugin::Default – Geo::GoogleEarth::Pluggable Default Plugin Methods"
---

<p>Geo::GoogleEarth::Pluggable::Plugin::Default – Geo::GoogleEarth::Pluggable Default Plugin Methods</p> <h2>METHODS</h2>
<p>Methods in this package are AUTOLOADed into the Geo::GoogleEarth::Pluggable::Folder namespace at runtime.</p> <h2>CONVENTIONS</h2>
<p>Plugin Naming Convention: Geo::GoogleEarth::Pluggable::Plugin::CPANID (e.g. &quot;MRDVT&quot;) Object Naming Convention: Geo::GoogleEarth::Pluggable::Contrib::&quot;$method&quot; (e.g. Point, CircleByCenterPoint)</p>
<p>You only need to have one plugin pointing to all of your contributed objects.</p>
<p>The package should be named after the plugin not the objects since there is a many to one relationship. (e.g. Geo-GoogleEarth-Pluggable-Plugin-MRDVT)</p> <h3>Point</h3>
<p>Constructs a new Placemark Point object and appends it to the parent folder object. Returns the object reference if you need to make any setting changes after construction.</p>

<pre>  my $point=$folder-&gt;Point(name=&gt;&quot;My Placemark&quot;,
                           lat=&gt;38.897607,
                           lon=&gt;-77.036554,
                           alt=&gt;0);
</pre> <h3>Polygon</h3>
<pre>  $folder-&gt;Polygon(
                   name        =&gt; &quot;My Polygon&quot;,
                   coordinates =&gt; [
                                    [ #outerBoundaryIs
                                      [ -95.74356, 29.61974 ],
                                      [ -95.74868, 29.62188 ],
                                      [ -95.74857, 29.62210 ],
                                      [ -95.74256, 29.62266 ],
                                      [ -95.74356, 29.61974 ],
                                    ],
                                    \@innerBoundaryIs1,
                                    \@innerBoundaryIs2,
                                    \@innerBoundaryIs3,
                                  ],
                   style       =&gt; $style,
                   open        =&gt; 1,
                   description =&gt; $html,
                  ),
</pre> <h3>MultiPolygon</h3>
<pre>  $folder-&gt;MultiPolygon(
                        name        =&gt; &quot;My MultiPolygon&quot;,
                        coordinates =&gt; [ #MultiGeometry
                                         [ #Polygon1
                                           [
                                             [ -95.45662, 29.77814 ],
                                             [ -95.45668, 29.77809 ],
                                             [ -95.45675, 29.77814 ],
                                             [ -95.45669, 29.77820 ],
                                             [ -95.45662, 29.77814 ],
                                           ],
                                           \@innerBoundaryIs1,
                                         ],
                                         [ #Polygon2
                                           [
                                             [ -95.45677, 29.77785 ],
                                             [ -95.45683, 29.77780 ],
                                             [ -95.45689, 29.77785 ],
                                             [ -95.45683, 29.77791 ],
                                             [ -95.45677, 29.77785 ],
                                           ],
                                         ],
                                       ],
                       );
</pre> <h3>LineString</h3>
<pre>  $folder-&gt;LineString(name=&gt;&quot;My Placemark&quot;,
                      coordinates=&gt;[
                                     [lat,lon,alt],
                                     {lat=&gt;$lat,lon=&gt;$lon,alt=&gt;$alt},
                                   ]);
</pre> <h3>LinearRing</h3>
<pre>  $folder-&gt;LinearRing(name=&gt;&quot;My Placemark&quot;,
                      coordinates=&gt;[
                                     [lat,lon,alt],
                                     {lat=&gt;$lat,lon=&gt;$lon,alt=&gt;$alt},
                                   ]);
</pre> <h2>TODO</h2>
<p>Need to determine what methods should be in the Folder package and what should be on the Plugin/Default package and why.</p> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable::Contrib::Point, Geo::GoogleEarth::Pluggable::Contrib::LineString, Geo::GoogleEarth::Pluggable::Contrib::LinearRing</p>
