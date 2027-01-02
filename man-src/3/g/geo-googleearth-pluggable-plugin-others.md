---
title: "Geo::GoogleEarth::Pluggable::Plugin::Others(3)"
name: "geo-googleearth-pluggable-plugin-others"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-plugin-others/"
description: "Geo::GoogleEarth::Pluggable::Plugin::Others – Geo::GoogleEarth::Pluggable Others Plugin Methods"
---

<p>Geo::GoogleEarth::Pluggable::Plugin::Others – Geo::GoogleEarth::Pluggable Others Plugin Methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new;
  my @point=$document-&gt;MultiPoint(%data); #()
  my $point=$document-&gt;MultiPoint(%data); #[]</code></pre><h2>METHODS</h2>
<p>Methods in this package are AUTOLOADed into the Geo::GoogleEarth::Pluggable::Folder namespace at runtime.</p> <h3>MultiPoint</h3>
<pre>  my @point=$document-&gt;MultiPoint(
                         name=&gt;&quot;Point&quot;,              #SCALAR sprintf(&quot;%s (%s)&quot;, $name, $index)
                         coordinates=&gt;[{}, {}, ...], #CODE ($index, $point)
                   #TODO#name=&gt;[&quot;pt1&quot;, &quot;pt2&quot;, ...],  #ARRAY
                   #TODO#name=&gt;sub{sprintf(&quot;Point %s is a %s&quot;, shift, ref(shift))},
                              );
</pre>
<p>Note: Currently coordinates must be {lat=&gt;$lat, lon=&gt;$lon, alt=&gt;$alt}</p>
<p>TODO: Coordinates can be any format supported by Placemark-&gt;coordinates</p>  <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable</p>
