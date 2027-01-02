---
title: "Geo::GoogleEarth::Pluggable(3)"
name: "geo-googleearth-pluggable"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-googleearth-pluggable/"
description: "Geo::GoogleEarth::Pluggable – Generates GoogleEarth Documents"
---

<p>Geo::GoogleEarth::Pluggable – Generates GoogleEarth Documents</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new(%data); #is a special Folder...
  my $folder  =$document-&gt;Folder(%data);                #isa Geo::GoogleEarth::Pluggable::Folder
  my $point   =$document-&gt;Point(%data);                 #isa Geo::GoogleEarth::Pluggable::Point
  my $netlink =$document-&gt;NetworkLink(%data);           #isa Geo::GoogleEarth::Pluggable::NetworkLink
  my $lookat  =$document-&gt;LookAt(%data);                #isa Geo::GoogleEarth::Pluggable::LookAt
  my $style   =$document-&gt;Style(%data);                 #isa Geo::GoogleEarth::Pluggable::Style
  print $document-&gt;render;</code></pre><p>KML CGI Example</p><pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new(name=&gt;"KML Document");
  print $document-&gt;header,
        $document-&gt;render;</code></pre><p>KMZ CGI Example</p><pre><code>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new(name=&gt;"KMZ Document");
  print $document-&gt;header_kmz,
        $document-&gt;archive;</code></pre><h2>DESCRIPTION</h2>
<p>Geo::GoogleEarth::Pluggable is a Perl object oriented interface that allows for the creation of XML documents that can be used with Google Earth.</p>
<p>Geo::GoogleEarth::Pluggable (aka Document) is a Geo::GoogleEarth::Pluggable::Folder with a render method.</p> <h3>Object Inheritance Graph</h3>
<pre>  --- Constructor -+- Base --- Folder    --- Document
                   |        |
                   |        +- Placemark -+- Point
                   |        |             +- LineString
                   |        |             +- LinearRing
                   |        |
                   |        +- StyleBase -+- Style
                   |        |             +- StyleMap
                   |        |
                   |        +- NetworkLink
                   |
                   +- LookAt
</pre> <h3>Constructors that append to the parent folder object</h3>
<p>Folder, NetworkLink, Point, LineString, LinearRing</p> <h3>Constructors that return objects for future use</h3>
<p><b>LookAt()</b>, <b>Style()</b>, <b>StyleMap()</b></p> <h3>Wrappers (what makes it easy)</h3>
<p>Style =&gt; IconStyle, LineStyle, PolyStyle, LabelStyle, ListStyle</p>
<p>Point =&gt; MultiPoint</p> <h2>USAGE</h2>
<p>This is all of the code you need to generate a complete Google Earth document.</p>

<pre>  use Geo::GoogleEarth::Pluggable;
  my $document=Geo::GoogleEarth::Pluggable-&gt;new;
  $document-&gt;Point(name=&gt;&quot;White House&quot;, lat=&gt;38.897337, lon=&gt;-77.036503);
  print $document-&gt;render;
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $document=Geo::GoogleEarth::Pluggable-&gt;new(name=&gt;&quot;My Name&quot;);
</pre> <h2>METHODS</h2> <h3>type</h3>
<p>Returns the object type.</p>

<pre>  my $type=$folder-&gt;type;
</pre> <h3>document</h3>
<p>Returns the document object.</p>
<p>All objects know to which document they belong even the document itself!</p> <h3>render</h3>
<p>Returns an XML document with an XML declaration and a root name of &quot;Document&quot;</p>

<pre>  print $document-&gt;render;
</pre> <h3>archive</h3>
<p>Returns a KMZ formatted Zipped archive of the XML document</p>

<pre>  print $document-&gt;archive;
</pre> <h3>xmlns</h3>
<p>Add or update a namespace</p>

<pre>  $document-&gt;xmlns-&gt;{&quot;namespace&quot;}=$url;
</pre>
<p>Delete a namespace</p>

<pre>  delete($document-&gt;xmlns-&gt;{&quot;xmlns:gx&quot;});
</pre>
<p>Replace all namespaces</p>

<pre>  $document-&gt;{&quot;xmlns&quot;}={namespace=&gt;$url};
</pre>
<p>Reset to default namespaces</p>

<pre>  delete($document-&gt;{&quot;xmlns&quot;});
</pre> <h3>nextId</h3>
<p>This method is in the document since all Styles and StyleMaps are in the document not folders.</p>

<pre>  my $id=$document-&gt;nextId($type); #$type in &quot;Style&quot; or &quot;StyleMap&quot;
</pre> <h3>header, header_kml</h3>
<p>Returns a header appropriate for a web application</p>

<pre>  Content-type: application/vnd.google-earth.kml+xml
  Content-Disposition: attachment; filename=filename.xls
  $document-&gt;header                                                       #embedded in browser
  $document-&gt;header(filename=&gt;&quot;filename.xls&quot;)                             #download prompt
  $document-&gt;header(content_type=&gt;&quot;application/vnd.google-earth.kml+xml&quot;) #default content type
</pre> <h3>header_kmz</h3>
<p>Returns a header appropriate for a web application</p>

<pre>  Content-type: application/vnd.google-earth.kml+xml
  Content-Disposition: attachment; filename=filename.xls
  $document-&gt;header_kmz                                                   #embedded in browser
  $document-&gt;header_kmz(filename=&gt;&quot;filename.xls&quot;)                         #download prompt
  $document-&gt;header_kmz(content_type=&gt;&quot;application/vnd.google-earth.kmz&quot;) #default content type
</pre> <h2>TODO</h2>
<dl> 
<dt>Support for default Polygon and Line styles that are nicer than GoogleEarth's</dt> 
 
<dt>Support for DateTime object in the constructor that is promoted to the LookAt object.</dt> 
 
<dt>Create a GPS::Point plugin (Promote tag as name and datetime to LookAt)</dt> 

</dl> <h2>BUGS</h2>
<p>Please log on RT and send to the geo-perl email list.</p> <h2>LIMITATIONS</h2> <h3>Not So Pretty XML</h3>
<p>The XML produced by XML::LibXML is not &quot;pretty&quot;. If you need pretty XML you must pass the output through xmllint or a simular product.</p>
<p>For example:</p>

<pre>  perl -MGeo::GoogleEarth::Pluggable -e &quot;print Geo::GoogleEarth::Pluggable-&gt;new-&gt;render&quot; | xmllint --format -
</pre> <h3>Write Only</h3>
<p>This package can only write KML and KMZ files. However, if you need to read KML files, please see the Geo::KML package's &quot;from&quot; method.</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis (mrdvt92)
  CPAN ID: MRDVT
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Geo::KML, XML::LibXML, XML::LibXML::LazyBuilder, Archive::Zip, IO::Scalar</p>
