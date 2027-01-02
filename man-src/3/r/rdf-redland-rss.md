---
title: "RDF::Redland::RSS(3)"
name: "rdf-redland-rss"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-rss/"
description: "RDF::Redland::RSS::Node – Redland RSS 1.0 Node Class"
---

<p>RDF::Redland::RSS – Redland RSS 1.0 Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland::RSS;
  ...
  my $rss=RDF::Redland::RSS-&gt;new_from_model($model);
  my $rss2=new RDF::Redland::RSS("http://example.com/test.rdf");
  ...
  for my $channel ($rss-&gt;channels) {
    ...
   print "channel title is ",$channel-&gt;title-&gt;as_string,"\n"; # UTF-8
  }
  my(@items)=$channel-&gt;items;
  # Print channel items (URI, title)
  for my $item (@items) {
    print "item ",$item-&gt;uri-&gt;as_string, " ", $item-&gt;title-&gt;as_string, "\n";
  }
  ...
  print $rss-&gt;as_xhtml(width =&gt; 320, align =&gt; 'right');</code></pre><h2>DESCRIPTION</h2>
<p>A class for processing RSS 1.0 as RDF, traversing the resulting graph using RSS propertiiies and formatting the output as XHTML.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new SOURCE_URI_STRING [BASE_URI_STRING]</dt> 
<dd>Process RSS 1.0 at source URI <i>SOURCE_URI_STRING</i>. If the <i>BASE_URI_STRING</i> string is given then use that as the base URI rather than the source URI.</dd> 
<dt>new MODEL</dt> 
<dd>Process RSS 1.0 from content stored in RDF::Redland::Model <i>MODEL</i>.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>channels</dt> 
<dd>Return the RSS channels (&lt;channel&gt; tags) as a list of RDF::Redland::RSS::Node objects.</dd> 
<dt>items</dt> 
<dd>Return the RSS items (&lt;item&gt; tags) as a list of RDF::Redland::RSS::Node objects.</dd> 
<dt>image</dt> 
<dd>Return the RSS 1.0 image (&lt;image&gt; tag) as an RDF::Redland::RSS::Node object.</dd> 
<dt>textinput</dt> 
<dd>Return the RSS 1.0 textinput (&lt;textinput&gt; tag) as an RDF::Redland::RSS::Node object.</dd> 
<dt>as_xhtml (key1 =&gt; value1, key2 =&gt; value2, ...)</dt> 
<dd>Return a formatted XHTML string (or full XHTML document) representing the RSS 1.0 content with various options set as listed in the section below. <p>The parameters to this method are mostly from the specification of the viewRssBox macro at http://macros.userland.com/viewRssBox</p> </dd>
</dl> <h2>AS_XHTML OPTIONS</h2>
<dl> 
<dt>boxTitle</dt> 
<dd>A string, is the text displayed in the title of the box. It defaults to the title element of the channel.</dd> 
<dt>align</dt> 
<dd>A string, has three possible values, left, right or the empty string. The HTML table is either left-aligned, right-aligned or not aligned. It defaults to the empty string.</dd> 
<dt>width</dt> 
<dd>A number, is the width of the box, in pixels. It defaults to 125. Note that the title bar determines the minimum width of the box, if you're having trouble getting it to be narrower, try shortening boxTitle.</dd> 
<dt>frameColor</dt> 
<dd>A string, is the hex browser color for the frame of the box. Defaults to &quot;#000000&quot;.</dd> 
<dt>titleBarTextColor</dt> 
<dd>A string, is the hex browser color for the text in the title bar of the box. Defalults to &quot;#000000&quot;.</dd> 
<dt>titleBarColor</dt> 
<dd>A string, is the hex browser color for the title bar of the box. Defaults to &quot;#ADD8E6&quot;.</dd> 
<dt>boxFillColor</dt> 
<dd>A string, is the hex browser color for the main part of the box. Defaults to &quot;#FFFFFF&quot;.</dd> 
<dt>time</dt> 
<dd>A string, is text that's displayed as the time to the right of the box title. Defaults to &quot;&quot;.</dd> 
<dt>hspace</dt> 
<dd>A number, is the number of pixels to the left and right of the box. Defaults to 0.</dd> 
<dt>vspace</dt> 
<dd>A number, is the number of pixels above and below the box. Defaults to 0.</dd> 
<dt>full</dt> 
<dd>If set to any value, returns a full XHTML document. Defaults to returning an HTML fragment.</dd> 
<dt>imageAlign</dt> 
<dd>A string, has two possible values, left or right. The channel image is either left-aligned or right-aligned. It defaults to right aligned.</dd>
</dl> <h2>NAME</h2>
<p>RDF::Redland::RSS::Node - Redland RSS 1.0 Node Class</p> <h2>DESCRIPTION</h2>
<p>Class representing concepts in an RSS 1.0 RDF graph.</p> <h2>CONSTRUCTORS</h2>
<p>No public constructors. Nodes are created either by methods of this class or RDF::Redland::RSS.</p> <h2>METHODS</h2>
<dl> 
<dt>title</dt> 
<dd>Get the RSS titles for channel, image, item or textinput. Returns either a list or first one found depending on calling context.</dd> 
<dt>link</dt> 
<dd>Get the RSS link for channel, image, item or textinput. Returns either a list or first one found depending on calling context.</dd> 
<dt>description</dt> 
<dd>Get the Dublin Core description element or RSS description for channel, item or textinput. Returns either a list or first one found depending on calling context.</dd> 
<dt>image_url</dt> 
<dd>Get the RSS image URL string for an image. Returns either a list or first one found depending on calling context.</dd> 
<dt>name</dt> 
<dd>Get the RSS name for a textinput. Returns either a list or first one found depending on calling context.</dd> 
<dt>items</dt> 
<dd>Get the RSS items in a channel as a list of RDF::Redland::RSS::Node objects.</dd> 
<dt>image</dt> 
<dd>Get the image of a channel as an RDF::Redland::RSS::Node object or undef if not present.</dd> 
<dt>textinput</dt> 
<dd>Get the textinput of a channel as an RDF::Redland::RSS::Node object or undef if not present.</dd> 
<dt>property PROPERTY</dt> 
<dd>Get the value of the named property off an RDF::Redland::RSS::Node where <i>PROPERTY</i> is an RDF::Redland::Node or RDF::Redland::RSS::Node. Returns a list of RDF::Redland::RSS::Node objects or first one found depending on calling context.</dd> 
<dt>properties</dt> 
<dd>Get all properties off the RDF::Redland::RSS::Node. Returns a list of RDF::Redland::RSS::Node objects.</dd> 
<dt>properties_with_ns_prefix NS_PREFIX</dt> 
<dd>Get all unique properties of the RDF::Redland::RSS::Node which have namespace URI prefix <i>NS_PREFIX</i>. Returns a list of the properties as RDF::Redland::RSS::Node objects.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Model and RSS 1.0 web pages at http://purl.org/rss/1.0/</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
