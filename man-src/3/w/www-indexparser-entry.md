---
title: "WWW::IndexParser::Entry(3)"
name: "www-indexparser-entry"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-indexparser-entry/"
description: "WWW::IndexParser::Entry – Object representing an item in a directory"
---

<p>WWW::IndexParser::Entry – Object representing an item in a directory</p> <h2>SYNOPSIS</h2>
<pre><code> my @files = WWW::IndexParser-&gt;new('http://www.james.rcpt.to/misc/');
 foreach my $file (@files) {
   print $file-&gt;url;
 }</code></pre><h2>DESCRIPTION</h2>
<p><b>WWW::IndexParser::Entry</b> is not used directly, but is the class of items returned by <b>WWW::IndexParser</b> when it successfully parses an auto index from a web server.</p> <h2>METHODS</h2>
<dl> 
<dt>filename</dt> 
 
<dt>url</dt> 
 
<dt>size</dt> 
 
<dt>size_units</dt> 
 
<dt>type</dt> 

</dl> <h2>OSNAMES</h2>
<p>any</p> <h2>AUTHOR</h2>
<p>James Bromberger &lt;james@rcpt.to&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 James Bromberger. All rights reserved. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
