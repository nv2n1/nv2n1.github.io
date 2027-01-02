---
title: "XML::TreePuller::CookBook::Intro(3)"
name: "xml-treepuller-cookbook-intro"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-treepuller-cookbook-intro/"
description: "XML::TreePuller::CookBook::Intro – Various ways to work with an Atom feed"
---

<p>XML::TreePuller::CookBook::Intro – Various ways to work with an Atom feed</p> <h2>ABOUT</h2>
<p>Atom documents are simple and small - they fit into RAM and don't have many nested elements. Processing them is straight forward and a good place to start learning.</p> <h3>Atom Format</h3>
<p>An Atom feed looks like this:</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;utf-8&quot;?&gt;
 
  &lt;feed xmlns=&quot;http://www.w3.org/2005/Atom&quot;&gt;
 
        &lt;title&gt;Example Feed&lt;/title&gt;
        &lt;subtitle&gt;A subtitle.&lt;/subtitle&gt;
        &lt;link href=&quot;http://example.org/feed/&quot; rel=&quot;self&quot; /&gt;
        &lt;link href=&quot;http://example.org/&quot; /&gt;
        &lt;id&gt;urn:uuid:60a76c80-d399-11d9-b91C-0003939e0af6&lt;/id&gt;
        &lt;updated&gt;2003-12-13T18:30:02Z&lt;/updated&gt;
        &lt;author&gt;
                &lt;name&gt;John Doe&lt;/name&gt;
                &lt;email&gt;johndoe@example.com&lt;/email&gt;
        &lt;/author&gt;
 
        &lt;entry&gt;
                &lt;title&gt;Atom-Powered Robots Run Amok&lt;/title&gt;
                &lt;link href=&quot;http://example.org/2003/12/13/atom03&quot; /&gt;
                &lt;link rel=&quot;alternate&quot; type=&quot;text/html&quot; href=&quot;http://example.org/2003/12/13/atom03.html&quot;/&gt;
                &lt;link rel=&quot;edit&quot; href=&quot;http://example.org/2003/12/13/atom03/edit&quot;/&gt;
                &lt;id&gt;urn:uuid:1225c695-cfb8-4ebb-aaaa-80da344efa6a&lt;/id&gt;
                &lt;updated&gt;2003-12-13T18:30:02Z&lt;/updated&gt;
                &lt;summary&gt;Some text.&lt;/summary&gt;
        &lt;/entry&gt;
 
  &lt;/feed&gt;
</pre> <h2>PROGRAMS</h2> <h3>Feed summaries</h3>
<p>Lets say you have 10 Atom feeds you are interested in subscribing to but you want to see what they have to offer as a summary; Perl to the rescue! The following script generates a report of an arbitrary number of Atom feeds off the Internet fetching them directly from a URL or a file. The format of the report is like this:</p>

<pre>  Feed: Example Feed
    * Atom-Powered Robots Run Amok
</pre>
<p>(that sure does sound like an interesting feed)</p>

<pre>  #!/usr/bin/env perl
  
  use strict;
  use warnings;
  
  use XML::TreePuller;
  
  foreach (@ARGV) {
        my $root = XML::TreePuller-&gt;parse(location =&gt; $_);
        my $title = $root-&gt;xpath('/feed/title')-&gt;text;
        
        print &quot;Feed: $title\n&quot;;
        foreach ($root-&gt;xpath('/feed/entry/title')) {   
                print &quot;  * &quot;, $_-&gt;text, &quot;\n&quot;;
        }
        
        print &quot;\n\n\n&quot;;
  }
</pre> <h3>Linking to entries</h3>
<p>Given an Atom feed what is the easiest way to build an HTML list of hyperlinks to the entries that are specified in it? We need to get the title which is stored in a single element and the hyperlink to the entry; there are multiple link elements and we only want one - the one with &quot;rel&quot; attribute value of &quot;alternate&quot;. XPath makes quick work of this.</p>

<pre>  #!/usr/bin/env perl
  use strict;
  use warnings;
  
  use XML::TreePuller;
  
  my $root = XML::TreePuller-&gt;parse(location =&gt; shift(@ARGV));
  
  print &quot;&lt;ul&gt;\n&quot;;
  
  foreach($root-&gt;xpath('/feed/entry')) {
        my $title = $_-&gt;xpath('//title')-&gt;text;
        #there are many link elements but we only want one of them
        my $to = $_-&gt;xpath(&quot;//link[\@rel='alternate']&quot;)-&gt;attribute('href');
  
        print &quot;  &lt;li&gt;&lt;a href=\&quot;$to\&quot;&gt;$title&lt;/a&gt;&lt;/li&gt;\n&quot;;
  }
  
  print &quot;&lt;/ul&gt;\n&quot;;
</pre> <h2>COPYRIGHT</h2>
<p>The ATOM example XML document was taken from Wikipedia at the following URL: http://en.wikipedia.org/w/index.php?title=Atom_(standard)&amp;oldid=353180236 and is available under the Creative Commons Attribution ShareAlike license</p>
<p>All other content is copyright Tyler Riddle; see the README for licensing terms.</p>
