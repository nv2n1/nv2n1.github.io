---
title: "MediaWiki::DumpFile::FastPages(3)"
name: "mediawiki-dumpfile-fastpages"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-dumpfile-fastpages/"
description: "MediaWiki::DumpFile::FastPages – Fastest way to parse a page dump file"
---

<p>MediaWiki::DumpFile::FastPages – Fastest way to parse a page dump file</p> <h2>SYNOPSIS</h2>
<pre><code>  use MediaWiki::DumpFile::FastPages;
  
  $pages = MediaWiki::DumpFile::FastPages-&gt;new($file);
  $pages = MediaWiki::DumpFile::FastPages-&gt;new(\*FH);
  
  while(($title, $text) = $pages-&gt;next) {
    print "Title: $title\n";
    print "Text: $text\n";
  }</code></pre><h2>ABOUT</h2>
<p>This is a subclass of MediaWiki::DumpFile::Pages that configures it to run in fast mode and uses a custom iterator that dispenses with the duck-typed MediaWiki::DumpFile::Pages::Page object that fast mode uses giving a slight processing speed boost.</p>
<p>See the MediaWiki::DumpFile::Pages documentation for information about fast mode.</p> <h2>METHODS</h2>
<p>All of the methods of MediaWiki::DumpFile::Pages are also available on this subclass.</p> <h3>new</h3>
<p>This is the constructor for this package. It is called with a single parameter: the location of a MediaWiki pages dump file or a reference to an already open file handle.</p> <h3>next</h3>
<p>Returns a two element list where the first element is the article title and the second element is the article text. Returns an empty list when there are no more pages available.</p> <h2>AUTHOR</h2>
<p>Tyler Riddle, &quot;&lt;triddle at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please see MediaWiki::DumpFile for information on how to report bugs in this software.</p> <h2>HISTORY</h2>
<p>This package originally started life as a very limited hack using only XML::LibXML::Reader and seeking to text and title nodes in the document. Implementing a parser for the full document was a daunting task and this package sat in the hopes that other people might find it useful.</p>
<p>Because XML::TreePuller can expose the underlying XML::LibXML::Reader object and sync itself back up after the cursor was moved out from underneath it, I was able to integrate the logic from this package into the main ::Pages parser.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 &quot;Tyler Riddle&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
