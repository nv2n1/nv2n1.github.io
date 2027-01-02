---
title: "Geo::GoogleEarth::Pluggable::NetworkLink(3)"
name: "geo-googleearth-pluggable-networklink"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-networklink/"
description: "Geo::GoogleEarth::Pluggable::NetworkLink – Geo::GoogleEarth::Pluggable::NetworkLink"
---

<p>Geo::GoogleEarth::Pluggable::NetworkLink – Geo::GoogleEarth::Pluggable::NetworkLink</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new;
  $document-&gt;NetworkLink(url=&gt;"./anotherdocument.cgi");</code></pre><h2>DESCRIPTION</h2>
<p>Geo::GoogleEarth::Pluggable::NetworkLink is a Geo::GoogleEarth::Pluggable::Base with a few other methods.</p> <h2>USAGE</h2>
<pre>  my $networklink=$document-&gt;NetworkLink(name=&gt;&quot;My NetworkLink&quot;,
                                         url=&gt;&quot;./anotherdocument.cgi&quot;);
</pre> <h3>type</h3>
<p>Returns the object type.</p>

<pre>  my $type=$networklink-&gt;type;
</pre> <h3>node</h3> <h3>url</h3>
<p>Sets or returns the Uniform Resource Locator (URL) for the NetworkLink</p>

<pre>  my $url=$networklink-&gt;url;
  $networklink-&gt;url(&quot;./newdoc.cgi&quot;);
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
<p>Geo::GoogleEarth::Pluggable creates a GoogleEarth Document.</p>
