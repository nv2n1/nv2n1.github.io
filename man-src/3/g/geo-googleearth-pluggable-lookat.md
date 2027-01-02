---
title: "Geo::GoogleEarth::Pluggable::LookAt(3)"
name: "geo-googleearth-pluggable-lookat"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-lookat/"
description: "Geo::GoogleEarth::Pluggable::LookAt – Geo::GoogleEarth::Pluggable LookAt package"
---

<p>Geo::GoogleEarth::Pluggable::LookAt – Geo::GoogleEarth::Pluggable LookAt package</p> <h2>SYNOPSIS</h2>
<pre><code>  my $lookat=$document-&gt;LookAt(
                               latitude  =&gt; 38.1741527,
                               longitude =&gt; -96.7839388,
                               range     =&gt; 3525808,
                               heading   =&gt; 0,
                               tilt      =&gt; 0,
                              );</code></pre><p>Assign LookAt during construction</p><pre><code>  my $folder=$document-&gt;Folder(name=&gt;"MyLook", lookat=&gt;$lookat);
  my $point=$folder-&gt;Point(lat=&gt;$lat, lon=&gt;$lon, lookat=&gt;$lookat);</code></pre><p>Assign LookAt afer construction</p><pre><code>  $document-&gt;lookat($lookat);
  $folder-&gt;lookat($lookat);
  $point-&gt;lookat($lookat);</code></pre><p>Do it all at one time</p><pre><code>  my $point=$folder-&gt;Point(lat    =&gt; $lat,
                           lon    =&gt; $lon,
                           lookat =&gt; $document-&gt;LookAt(%data));</code></pre><h2>DESCRIPTION</h2>
<p>Provides a way to configure a LookAt for all Folders and Placemarks.</p>  <h2>CONSTRUCTOR</h2>
<p>All Folder objects have a LookAt constructor.</p>

<pre>  my $object=$document-&gt;LookAt(%data);
  my $object=$folder-&gt;LookAt(%data);
</pre> <h3>new</h3> <h3>type</h3>
<p>Returns the object type.</p>

<pre>  my $type=$lookat-&gt;type;
</pre> <h3>latitude</h3> <h3>longitude</h3> <h3>range</h3> <h3>tilt</h3> <h3>heading</h3> <h3>node</h3>
<p>Returns the XML::LibXML::LazyBuilder element for the LookAt object.</p> <h2>BUGS</h2>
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
