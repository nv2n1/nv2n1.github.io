---
title: "Geo::GoogleEarth::Pluggable::Contrib::Point(3)"
name: "geo-googleearth-pluggable-contrib-point"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-contrib-point/"
description: "Geo::GoogleEarth::Pluggable::Contrib::Point – Geo::GoogleEarth::Pluggable Point Object"
---

<p>Geo::GoogleEarth::Pluggable::Contrib::Point – Geo::GoogleEarth::Pluggable Point Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new();
  $document-&gt;Point();</code></pre><h2>DESCRIPTION</h2>
<p>Geo::GoogleEarth::Pluggable::Contrib::Point is a Geo::GoogleEarth::Pluggable::Placemark with a few other methods.</p> <h2>USAGE</h2>
<pre>  my $placemark=$document-&gt;Point(name=&gt;&quot;Point Name&quot;,
                                 lat=&gt;$lat,
                                 lon=&gt;$lon,
                                 alt=&gt;$alt);
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $placemark=$document-&gt;Point(
              name       =&gt; &quot;White House&quot;,
              lat        =&gt; 38.89769,       #signed decimal degrees WGS-84
              lon        =&gt; -77.036549,     #signed decimal degrees WGS-84
              alt        =&gt; 30,             #meters above ellipsoid WGS-84
            );
</pre> <h2>METHODS</h2> <h3>subnode</h3> <h3>lat</h3>
<p>Sets or returns latitude. The format is signed decimal degrees WGS-84.</p>

<pre>  my $lat=$placemark-&gt;lat;
</pre> <h3>lon</h3>
<p>Sets or returns longitude. The format is signed decimal degrees WGS-84.</p>

<pre>  my $lon=$placemark-&gt;lon;
</pre> <h3>alt</h3>
<p>Sets or returns altitude. The units are meters above the ellipsoid WGS-84.</p>

<pre>  my $alt=$placemark-&gt;alt;
</pre>
<p>Typically, Google Earth &quot;snaps&quot; Placemarks to the surface regardless of how the altitude is set.</p> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable, XML::LibXML::LazyBuilder, Geo::GoogleEarth::Pluggable::Placemark</p>
