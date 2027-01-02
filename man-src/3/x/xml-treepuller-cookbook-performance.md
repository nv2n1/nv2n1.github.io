---
title: "XML::TreePuller::CookBook::Performance(3)"
name: "xml-treepuller-cookbook-performance"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-treepuller-cookbook-performance/"
description: "XML::TreePuller::CookBook::Performance – Increasing the rate of data through XML::TreePuller"
---

<p>XML::TreePuller::CookBook::Performance – Increasing the rate of data through XML::TreePuller</p> <h2>ABOUT</h2>
<p>Wikipedia (and MediaWiki) dump files present interesting parsing challenges - they are not of a high complexity but they do get to be very large; the English Wikipedia dump file is around 24 gigabytes and the dump file that has all of the revisions ever made is estimated to be around 1.5 terabytes (or larger). We'll cover parsing the Wikipedia dump files in faster and faster ways.</p> <h3>Wikipedia dump format</h3>
<p>The dump file looks a little something like this:</p>

<pre>  &lt;mediawiki version=&quot;0.4&quot;&gt;
    &lt;siteinfo&gt;
      &lt;sitename&gt;Wikipedia&lt;/sitename&gt;
      &lt;namespaces&gt;
        &lt;namespace key=&quot;0&quot;/&gt;
        &lt;namespace key=&quot;1&quot;&gt;Talk&lt;/namespace&gt;
      &lt;/namespaces&gt;
    &lt;/siteinfo&gt;
    &lt;page&gt;
      &lt;title&gt;Perl&lt;/title&gt;
      &lt;revision&gt;
        &lt;contributor&gt;
          &lt;username&gt;A Random Monger&lt;/username&gt;
        &lt;/contributor&gt;
        &lt;text&gt;A nifty little language if I do say so myself!&lt;/text&gt;
      &lt;/revision&gt;
    &lt;/page&gt;
    &lt;!-- 24 gigabytes more of XML goes here&gt;
    &lt;page&gt;
      &lt;title&gt;C&lt;/title&gt;
      &lt;revision&gt;
        &lt;contributor&gt;
          &lt;username&gt;A Random Monger&lt;/username&gt;
        &lt;/contributor&gt;
        &lt;text&gt;Faster and even more dangerous.&lt;/text&gt;
      &lt;/revision&gt;
    &lt;/page&gt;
  &lt;/mediawiki&gt;
</pre> <h2>PROGRAMS</h2> <h3>Print out a report from the dump file</h3>
<p>Lets build a report from the dump file: it'll contain the version of the dump file, the site name, and the list of page titles.</p>
<p>The most important thing to keep in mind with big dump files is that they are to large to fit the entire document into RAM. Because of this we need to have XML::TreePuller break the document up into chunks that will fit. We also want to access the version attribute on the root node but with out having the entire document read into memory.</p>

<pre>  #!/usr/bin/env perl
  use strict;
  use warnings;
  
  use XML::TreePuller;
  
  my $xml = XML::TreePuller-&gt;new(location =&gt; shift(@ARGV));
  #read the mediawiki element but stop short
  #of reading in a subelement 
  $xml-&gt;iterate_at('/mediawiki' =&gt; 'short');
  $xml-&gt;iterate_at('/mediawiki/siteinfo/sitename' =&gt; 'subtree');
  $xml-&gt;iterate_at('/mediawiki/page' =&gt; 'subtree');
  print &quot;Dump version: &quot;, $xml-&gt;next-&gt;attribute('version'), &quot;\n&quot;;
  print &quot;Sitename: &quot;, $xml-&gt;next-&gt;text, &quot;\n&quot;;
  
  while($_ = $xml-&gt;next) {
        #note that the root element is page, not mediawiki
        print '  * ', $_-&gt;xpath('/page/title')-&gt;text, &quot;\n&quot;;
  }
</pre> <h3>Print page titles and text</h3>
<p>Because the English Wikipedia dump files are so large parsing them has been turned into a shoot-out to gauge the speed of various XML processing systems. The shoot-out is to print all the page titles and contents to STDOUT. This example processes the XML input of the simple English Wikipedia at 3.45 MiB/sec.</p>

<pre>  use strict;
  use warnings;
  use XML::TreePuller;
  binmode(STDOUT, ':utf8');
  my $xml = XML::TreePuller-&gt;new(location =&gt; shift(@ARGV));
  $xml-&gt;iterate_at('/mediawiki/page', 'subtree');
  while(defined(my $e = $xml-&gt;next)) {
        my $t = $e-&gt;xpath('/page');
        
        print 'Title: ', $e-&gt;xpath('/page/title')-&gt;text, &quot;\n&quot;;
        print $e-&gt;xpath('/page/revision/text')-&gt;text;
  }
</pre> <h3>Print page titles and text but faster</h3>
<p>The previous example does not really use any of the features of XPath that warrant the additional processing overhead of involving it in our code. We can replace the <b>xpath()</b> calls with <b>get_elements()</b> which has less features but is faster. This code processes the XML input at 6.68 MiB/sec.</p>

<pre>  use strict;
  use warnings;
  use XML::TreePuller;
  binmode(STDOUT, ':utf8');
  my $xml = XML::TreePuller-&gt;new(location =&gt; shift(@ARGV));
  $xml-&gt;iterate_at('/mediawiki/page', 'subtree');
  while(defined(my $e = $xml-&gt;next)) {
        my $t = $e-&gt;xpath('/page');
        
        print 'Title: ', $e-&gt;get_elements('title')-&gt;text, &quot;\n&quot;;
        print $e-&gt;get_elements('revision/text')-&gt;text;
  }
</pre> <h3>Print page titles and text - also faster</h3>
<p>There is one more way to solve this particular problem: we can ask the engine to iterate on both page title and text elements. This example runs at 7.9 MiB/sec.</p>

<pre>  use strict;
  use warnings;
  use XML::TreePuller;
  binmode(STDOUT, ':utf8');
  my $xml = XML::TreePuller-&gt;new(location =&gt; shift(@ARGV));
  $xml-&gt;iterate_at('/mediawiki/page/title', 'subtree');
  $xml-&gt;iterate_at('/mediawiki/page/revision/text', 'subtree');
  while(defined(my $e = $xml-&gt;next)) {
        print 'Title: ', $e-&gt;text, &quot;\n&quot;;
        print $xml-&gt;next-&gt;text, &quot;\n&quot;;
  }
</pre> <h2>COPYRIGHT</h2>
<p>All content is copyright Tyler Riddle; see the README for licensing terms.</p>
