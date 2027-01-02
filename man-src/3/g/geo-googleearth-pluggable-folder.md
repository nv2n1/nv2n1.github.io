---
title: "Geo::GoogleEarth::Pluggable::Folder(3)"
name: "geo-googleearth-pluggable-folder"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable-folder/"
description: "Geo::GoogleEarth::Pluggable::Folder – Geo::GoogleEarth::Pluggable::Folder object"
---

<p>Geo::GoogleEarth::Pluggable::Folder – Geo::GoogleEarth::Pluggable::Folder object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new;
  my $folder=$document-&gt;Folder(name=&gt;"My Folder");</code></pre><h2>DESCRIPTION</h2>
<p>Geo::GoogleEarth::Pluggable::Folder is a Geo::GoogleEarth::Pluggable::Base with a few other methods.</p> <h2>USAGE</h2>
<pre>  my $folder=$document-&gt;Folder();  #add folder to $document
  my $subfolder=$folder-&gt;Folder(); #add folder to $folder
</pre> <h2>METHODS</h2> <h3>initialize</h3>
<p>We overide the default &quot;initialize&quot; method in order to append the &quot;plugins&quot; method from Module::Pluggable on to the packages list of the Method::Autoload package.</p>
<p>The &quot;packages&quot; property is what is needed by Method::Autoload package. The &quot;plugins&quot; method is what is provided by Module::Pluggable. So, the Folder package now has available to it every method in the &quot;Plugins&quot; folder at runtime.</p> <h3>Folder</h3>
<p>Constructs a new Folder object and appends it to the parent folder object. Returns the object reference if you need to make any setting changes after construction.</p>

<pre>  my $folder=$folder-&gt;Folder(name=&gt;&quot;My Folder&quot;);
  $folder-&gt;Folder(name=&gt;&quot;My Folder&quot;);
</pre> <h3>NetworkLink</h3>
<p>Constructs a new NetworkLink object and appends it to the parent folder object. Returns the object reference if you need to make any setting changes after construction.</p>

<pre>  $folder-&gt;NetworkLink(name=&gt;&quot;My NetworkLink&quot;, url=&gt;&quot;./anotherdoc.kml&quot;);
</pre> <h3>LookAt</h3>
<p>Constructs a new LookAt object and returns the object reference to assign to other object &quot;lookat&quot; properties.</p>

<pre>  $document-&gt;LookAt(
                    latitude  =&gt; $lat,    #decimal degrees
                    longitude =&gt; $lon,    #decimal degrees
                    range     =&gt; $range,  #meters
                    tilt      =&gt; $tilt,   #decimal degrees from veritical
                    heading   =&gt; $header, #decimal degrees from North
                   );
</pre> <h3>type</h3>
<p>Returns the object type.</p>

<pre>  my $type=$folder-&gt;type;
</pre> <h3>node</h3> <h3>data</h3>
<p>Pushes arguments onto data array and returns an array or reference that holds folder object content. This is a list of objects that supports a type and structure method.</p>

<pre>  my $data=$folder-&gt;data;
  my @data=$folder-&gt;data;
  $folder-&gt;data($placemark);
</pre> <h3>open</h3> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>LIMITATIONS</h2>
<p>Due to limitations in Perl hashes, it is not possible to specify the order of certain elements and attributes in the XML.</p>  <h2>SUPPORT</h2>
<p>Try geo-perl email list.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::GoogleEarth::Pluggable, Module::Pluggable Method::Autoload, XML::LibXML::LazyBuilder</p>
