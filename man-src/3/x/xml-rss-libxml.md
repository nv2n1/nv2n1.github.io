---
title: "XML::RSS::LibXML(3)"
name: "xml-rss-libxml"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rss-libxml/"
description: "XML::RSS::LibXML – XML::RSS with XML::LibXML"
---

<p>XML::RSS::LibXML – XML::RSS with XML::LibXML</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::RSS::LibXML;
  my $rss = XML::RSS::LibXML-&gt;new;
  $rss-&gt;parsefile($file);
  print "channel: $rss-&gt;{channel}-&gt;{title}\n";
  foreach my $item (@{ $rss-&gt;{items} }) {
     print "  item: $item-&gt;{title} ($item-&gt;{link})\n";
  }
  # Add custom modules
  $rss-&gt;add_module(uri =&gt; $uri, prefix =&gt; $prefix);
  # See docs for XML::RSS for these
  $rss-&gt;channel(...);
  $rss-&gt;add_item(...);
  $rss-&gt;image(...);
  $rss-&gt;textinput(...);
  $rss-&gt;save(...);
  $rss-&gt;as_string($format);
  # XML::RSS::LibXML only methods
  my $version     = $rss-&gt;version;
  my $base        = $rss-&gt;base;
  my $hash        = $rss-&gt;namespaces;
  my $list        = $rss-&gt;items;
  my $encoding    = $rss-&gt;encoding;
  my $modules     = $rss-&gt;modules;
  my $output      = $rss-&gt;output;
  my $stylesheets = $rss-&gt;stylesheets;
  my $num_items   = $rss-&gt;num_items;</code></pre><h2>DESCRIPTION</h2>
<p>XML::RSS::LibXML uses XML::LibXML (libxml2) for parsing RSS instead of XML::RSS' XML::Parser (expat), while trying to keep interface compatibility with XML::RSS.</p>
<p>XML::RSS is an extremely handy tool, but it is unfortunately not exactly the most lean or efficient RSS parser, especially in a long-running process. So for a long time I had been using my own version of RSS parser to get the maximum speed and efficiency - this is the re-packaged version of that module, such that it adheres to the XML::RSS interface.</p>
<p>Use this module when you have severe performance requirements working with RSS files.</p> <h2>VERSION 0.3105</h2>
<p>The original XML::RSS has been evolving in fairly rapid manner lately, and that meant that there were a lot of features to keep up with. To keep compatibility, I've had to pretty much rewrite the module from ground up.</p>
<p>Now XML::RSS::LibXML is *almost* compatible with XML::RSS. If there are problems, please send in bug reports (or more preferrably, patches ;)</p> <h2>COMPATIBILITY</h2>
<p>There seems to be a bit of confusion as to how compatible XML::RSS::LibXML is with XML::RSS: XML::RSS::LibXML is <b>NOT</b> 100% compatible with XML::RSS. For instance XML::RS::LibXML does not do a complete parsing of the XML document because of the way we deal with XPath and libxml's DOM (see CAVEATS below)</p>
<p>On top of that, I originally wrote XML::RSS::LibXML as sort of a fast replacement for XML::RAI, which looked cool in terms of abstracting the various modules. And therefore versions prior to 0.02 worked more like XML::RAI rather than XML::RSS. That was a mistake in hind sight, so it has been addressed (Since XML::RSS::LibXML version 0.08, it even supports writing RSS :)</p>
<p>From now on XML::RSS::LibXML will try to match XML::RSS's functionality as much as possible in terms of parsing RSS feeds. Please send in patches and any tests that may be useful!</p> <h2>PARSED STRUCTURE</h2>
<p>Once parsed the resulting data structure resembles that of XML::RSS. However, as one addition/improvement, XML::RSS::LibXML uses a technique to allow users to access complex data structures that XML::RSS doesn't support as of this writing.</p>
<p>For example, suppose you have a tag like the following:</p>

<pre>  &lt;rss version=&quot;2.0&quot; xml:base=&quot;http://example.com/&quot;&gt;
  ...
    &lt;channel&gt;
      &lt;tag attr1=&quot;val1&quot; attr2=&quot;val3&quot;&gt;foo bar baz&lt;/tag&gt;
    &lt;/channel&gt;
  &lt;/rss&gt;
</pre>
<p>All of the fields in this construct can be accessed like so:</p>

<pre>  $rss-&gt;channel-&gt;{tag}        # &quot;foo bar baz&quot;
  $rss-&gt;channel-&gt;{tag}{attr1} # &quot;val1&quot;
  $rss-&gt;channel-&gt;{tag}{attr2} # &quot;val2&quot;
</pre>
<p>See XML::RSS::LibXML::MagicElement for details.</p> <h2>METHODS</h2> <h3>new(%args)</h3>
<p>Creates a new instance of XML::RSS::LibXML. You may specify a version or an XML base in the constructor args to control which output format <b>as_string()</b> will use.</p>

<pre>  XML::RSS::LibXML-&gt;new(version =&gt; '1.0', base =&gt; 'http://example.com/');
</pre>
<p>The XML base will be included only in RSS 2.0 output. You can also specify the encoding that you expect this RSS object to use when creating an RSS string</p>

<pre>  XML::RSS::LiBXML-&gt;new(encoding =&gt; 'euc-jp');
</pre> <h3>parse($string)</h3>
<p>Parse a string containing RSS.</p> <h3>parsefile($filename)</h3>
<p>Parse an RSS file specified by $filename</p> <h3>channel(%args)</h3> <h3>add_item(%args)</h3> <h3>image(%args)</h3> <h3>textinput(%args)</h3>
<p>These methods are used to generate RSS. See the documentation for XML::RSS for details. Currently RSS version 0.9, 1.0, and 2.0 are supported.</p>
<p>Additionally, add_item takes an extra parameter, &quot;mode&quot;, which allows you to add items either in front of the list or at the end of the list:</p>

<pre>   $rss-&gt;add_item(
      mode =&gt; &quot;append&quot;,
      title =&gt; &quot;...&quot;,
      link  =&gt; &quot;...&quot;,
   );
   $rss-&gt;add_item(
      mode =&gt; &quot;insert&quot;,
      title =&gt; &quot;...&quot;,
      link  =&gt; &quot;...&quot;,
   );
</pre>
<p>By default, items are appended to the end of the list</p> <h3>as_string($format)</h3>
<p>Return the string representation of the parsed RSS. If $format is true, this flag is passed to the underlying XML::LibXML object's <b>toString()</b> method.</p>
<p>By default, $format is true.</p> <h3>add_module(uri =&gt; $uri, prefix =&gt; $prefix)</h3>
<p>Adds a new module. You should do this before parsing the RSS. XML::RSS::LibXML understands a few modules by default:</p>

<pre>    rdf     =&gt; &quot;http://www.w3.org/1999/02/22-rdf-syntax-ns#&quot;,
    dc      =&gt; &quot;http://purl.org/dc/elements/1.1/&quot;,
    syn     =&gt; &quot;http://purl.org/rss/1.0/modules/syndication/&quot;,
    admin   =&gt; &quot;http://webns.net/mvcb/&quot;,
    content =&gt; &quot;http://purl.org/rss/1.0/modules/content/&quot;,
    cc      =&gt; &quot;http://web.resource.org/cc/&quot;,
    taxo    =&gt; &quot;http://purl.org/rss/1.0/modules/taxonomy/&quot;,
</pre>
<p>So you do not need to add these explicitly.</p> <h3>save($file)</h3>
<p>Saves the RSS to a file</p> <h3><b>items()</b></h3>
<p>Syntactic sugar to allow statement like this:</p>

<pre>  foreach my $item ($rss-&gt;items) {
    ...
  }
</pre>
<p>Instead of</p>

<pre>  foreach my $item (@{$rss-&gt;{items}}) {
    ...
  }
</pre>
<p>In scalar context, returns the reference to the list of items.</p> <h3><b>create_libxml()</b></h3>
<p>Creates, configures, and returns an XML::LibXML object. Used by parse() to instantiate the parser used to parse the feed.</p> <h2>PERFORMANCE</h2>
<p>Here's a simple benchmark using benchmark.pl in this distribution, using XML::RSS 1.29_02 and XML::RSS::LibXML 0.30</p>

<pre>  daisuke@beefcake XML-RSS-LibXML$ perl -Mblib tools/benchmark.pl t/data/rss20.xml 
  XML::RSS -&gt; 1.29_02
  XML::RSS::LibXML -&gt; 0.30
               Rate        rss rss_libxml
  rss        25.6/s         --       -67%
  rss_libxml 78.1/s       205%         --
</pre> <h2>CAVEATS</h2>
<p>- Only first level data under &lt;channel&gt; and &lt;item&gt; tags are examined. So if you have complex data, this module will not pick it up. For most of the cases, this will suffice, though.</p>
<p>- Namespace for namespaced attributes aren't properly parsed as part of the structure. Hopefully your RSS doesn't do something like this:</p>

<pre>  &lt;foo bar:baz=&quot;whee&quot;&gt;
</pre>
<p>You won't be able to get at &quot;bar&quot; in this case:</p>

<pre>  $xml-&gt;{foo}{baz}; # &quot;whee&quot;
  $xml-&gt;{foo}{bar}{baz}; # nope
</pre>
<p>- Some of the structures will need to be handled via XML::RSS::LibXML::MagicElement. For example, XML::RSS's SYNOPSIS shows a snippet like this:</p>

<pre>  $rss-&gt;add_item(title =&gt; &quot;GTKeyboard 0.85&quot;,
     # creates a guid field with permaLink=true
     permaLink  =&gt; &quot;http://freshmeat.net/news/1999/06/21/930003829.html&quot;,
     # alternately creates a guid field with permaLink=false
     # guid     =&gt; &quot;gtkeyboard-0.85
     enclosure   =&gt; { url=&gt; 'http://example.com/torrent', type=&gt;&quot;application/x-bittorrent&quot; },
     description =&gt; 'blah blah'
  );
</pre>
<p>However, the enclosure element will need to be an object:</p>

<pre>  enclosure =&gt; XML::RSS::LibXML::MagicElement-&gt;new(
    attributes =&gt; {
       url =&gt; 'http://example.com/torrent', 
       type=&gt;&quot;application/x-bittorrent&quot; 
    },
  );
</pre>
<p>- Some elements such as permaLink elements are not really parsed such that it can be serialized and parsed back and force. I could fix this, but that would break some compatibility with XML::RSS</p> <h2>TODO</h2>
<p>Tests. Currently tests are simply stolen from XML::RSS. It would be nice to have tests that do more extensive testing for correctness</p> <h2>SEE ALSO</h2>
<p>XML::RSS, XML::LibXML, XML::LibXML::XPathContext</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005-2007 Daisuke Maki &lt;dmaki@cpan.org&gt;, Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;. All rights reserved.</p>
<p>Many tests were shamelessly borrowed from XML::RSS 1.29_02</p>
<p>Development partially funded by Brazil, Ltd. &lt;http://b.razil.jp&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
