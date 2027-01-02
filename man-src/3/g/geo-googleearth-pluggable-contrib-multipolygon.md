---
title: "Geo::GoogleEarth::Pluggable::Contrib::MultiPolygon(3)"
name: "geo-googleearth-pluggable-contrib-multipolygon"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-contrib-multipolygon/"
description: "Geo::GoogleEarth::Pluggable::Contrib::MultiPolygon – Geo::GoogleEarth::Pluggable MultiPolygon Object"
---

<p>Geo::GoogleEarth::Pluggable::Contrib::MultiPolygon – Geo::GoogleEarth::Pluggable MultiPolygon Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new();
  $document-&gt;MultiPolygon();</code></pre><h2>DESCRIPTION</h2>
<p>Geo::GoogleEarth::Pluggable::Contrib::MultiPolygon is a Geo::GoogleEarth::Pluggable::Placemark.</p> <h2>USAGE</h2>
<p>#Note: lon, lat, alt like GeoJSON.</p>

<pre>  my $placemark=$document-&gt;MultiPolygon(
                                   name        =&gt; &quot;MultiPolygon Name&quot;,
                                   coordinates =&gt; [
                                                    [ #outerBoundaryIs
                                                      [lon, lat ,alt],
                                                      [lon, lat ,alt],
                                                      [lon, lat ,alt],
                                                      ...
                                                    ],
                                                    [ #innerBoundaryIs
                                                      [lon, lat ,alt],
                                                      [lon, lat ,alt],
                                                      [lon, lat ,alt],
                                                    ]
                                                  ],
                                  );
</pre> <h2>CONSTRUCTOR</h2>
<pre>  my $placemark=$document-&gt;MultiPolygon();
</pre> <h2>METHODS</h2> <h3>subnode</h3> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>SUPPORT</h2>
<p>Try geo-perl email list.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable, XML::LibXML::LazyBuilder, Geo::GoogleEarth::Pluggable::Placemark</p>
