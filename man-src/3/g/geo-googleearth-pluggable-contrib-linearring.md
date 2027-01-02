---
title: "Geo::GoogleEarth::Pluggable::Contrib::LinearRing(3)"
name: "geo-googleearth-pluggable-contrib-linearring"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-contrib-linearring/"
description: "Geo::GoogleEarth::Pluggable::Contrib::LinearRing – Geo::GoogleEarth::Pluggable LinearRing Object"
---

<p>Geo::GoogleEarth::Pluggable::Contrib::LinearRing – Geo::GoogleEarth::Pluggable LinearRing Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new();
  $document-&gt;LinearRing();</code></pre><h2>DESCRIPTION</h2>
<p>Geo::GoogleEarth::Pluggable::Contrib::LinearRing is a Geo::GoogleEarth::Pluggable::Placemark with a few other methods.</p> <h2>USAGE</h2>
<pre>  my $placemark=$document-&gt;LinearRing(name=&gt;&quot;LinearRing Name&quot;,
                                   coordinates=&gt;[[lat,lon,alt],
                                                 [lat,lon,alt],...]);
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $placemark=$document-&gt;LinearRing();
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
