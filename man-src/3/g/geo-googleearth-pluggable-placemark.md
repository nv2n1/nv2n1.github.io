---
title: "Geo::GoogleEarth::Pluggable::Placemark(3)"
name: "geo-googleearth-pluggable-placemark"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-placemark/"
description: "Geo::GoogleEarth::Pluggable::Placemark – Base Object for Geo::GoogleEarth::Pluggable Placemarks"
---

<p>Geo::GoogleEarth::Pluggable::Placemark – Base Object for Geo::GoogleEarth::Pluggable Placemarks</p> <h2>SYNOPSIS</h2>
<pre><code>  use base qw{Geo::GoogleEarth::Pluggable::Placemark};</code></pre><h2>DESCRIPTION</h2>
<p>The is the base of all Geo::GoogleEarth::Pluggable packages.</p>  <h2>METHODS</h2> <h3>type</h3> <h3>style</h3>
<p>Sets or returns the Placemark Style or StyleMap object.</p>
<p>style=&gt;$style is a short cut for styleUrl=&gt;$style-&gt;url</p> <h3>styleUrl</h3>
<p>This overrides style-&gt;url if defined.</p> <h3>LookAt</h3>
<p>Sets or returns the LookAt Object</p> <h3>visibility</h3>
<p>Sets or returns visibility. The value is either 1 or 0 but defaults to undef which the same as 1.</p>

<pre>  my $visibility=$placemark-&gt;visibility;
</pre> <h3>node</h3> <h3>coordinates</h3>
<p>The coordinates array is used consistantly for all placemark objects.</p>

<pre>  my $coordinates=$placemark-&gt;coordinates(
                              [
                                [$lon, $lat, $alt],
                                {lat=&gt;$lat, lon=&gt;$lon, alt=&gt;$alt},
                                GPS::Point,
                                Geo::Point,
                                Net::GPSD::Point,
                              ]
                            );
  my $coordinates=$placemark-&gt;coordinates(
                             Geo::Line,          #TODO
                            );
</pre> <h3>coordinates_stringify</h3> <h3>point_stringify</h3>
<pre>  my $string=$placemark-&gt;point_stringify($point); #returns &quot;$lon,$lat,$alt&quot;
</pre> <h3>point_normalize</h3>
<p>Most of this code was taken from GPS::Point-&gt;initializeMulti</p>

<pre>  my $data=$placemark-&gt;point_normalize($point); #returns {lat=&gt;$lat,lon=&gt;$lon,alt=&gt;$alt}
</pre> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable, Scalar::Util, XML::LibXML::LazyBuilder</p>
