---
title: "HTML::Microformats::Format::geo(3)"
name: "html-microformats-format-geo"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-geo/"
description: "HTML::Microformats::Format::geo – the geo microformat"
---

<p>HTML::Microformats::Format::geo – the geo microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::geo;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @geos    = HTML::Microformats::Format::geo-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $geo (@geos)
 {
   printf("%s;%s\n", $geo-&gt;get_latitude, $geo-&gt;get_longitude);
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::geo inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Method</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;to_kml&quot; <p>This method exports the geo object as KML. It requires RDF::KML::Exporter to work, and will throw an error at run-time if it's not available.</p> </dd>
</dl> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::geo supports geo as described at &lt;http://microformats.org/wiki/geo&gt;, with the following additions:</p>
<ul> <li>'altitude' property <p>You may provide an altitude as either a number (taken to be metres above sea level) or an embedded hMeasure. e.g.:</p>  <pre> &lt;span class=&quot;geo&quot;&gt;
  lat:  &lt;span class=&quot;latitude&quot;&gt;12.34&lt;/span&gt;,
  long: &lt;span class=&quot;longitude&quot;&gt;56.78&lt;/span&gt;,
  alt:  &lt;span class=&quot;altitude&quot;&gt;90&lt;/span&gt; metres.
 &lt;/span&gt;
 
 &lt;span class=&quot;geo&quot;&gt;
  lat:  &lt;span class=&quot;latitude&quot;&gt;12.34&lt;/span&gt;,
  long: &lt;span class=&quot;longitude&quot;&gt;56.78&lt;/span&gt;,
  alt:  &lt;span class=&quot;altitude hmeasure&quot;&gt;
          &lt;span class=&quot;num&quot;&gt;90&lt;/span&gt;
          &lt;span class=&quot;unit&quot;&gt;m&lt;/span&gt;
        &lt;/span&gt;.
 &lt;/span&gt;
    </pre> </li> <li>'body' and 'reference-frame' <p>The geo microformat is normally only defined for WGS84 co-ordinates on Earth. Using 'body' and 'reference-frame' properties (each of which take string values), you may give co-ordinates on other planets, asteroids, moons, etc; or on Earth but using a non-WGS84 system.</p> </li>
</ul> <h2>RDF OUTPUT</h2>
<p>Data is returned using the W3C's vCard vocabulary (&lt;http://www.w3.org/2006/vcard/ns#&gt;) and the W3C's WGS84 vocabulary (&lt;http://www.w3.org/2003/01/geo/wgs84_pos#&gt;).</p>
<p>For non-WGS84 co-ordinates, UNGEO (&lt;http://buzzword.org.uk/rdf/ungeo#&gt;) is used instead.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats, HTML::Microformats::Format::hCard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
