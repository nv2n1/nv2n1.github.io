---
title: "URI::Title(3)"
name: "uri-title"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-title/"
description: "URI::Title – get the titles of things on the web in a sensible way"
---

<p>URI::Title – get the titles of things on the web in a sensible way</p> <h2>VERSION</h2>
<p>version 1.904</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::Title qw( title );
  my $title = title('http://microsoft.com');
  print "Title is $title\n";</code></pre><h2>DESCRIPTION</h2>
<p>I keep having to find the title of things on the web. This seems like a really simple request, just <b>get()</b> the object, parse for a title tag, you're done. Ha, I wish. There are several problems with this approach:</p>
<dl> 
<dt>What if the resource is on a very slow server? Do we wait for ever or what?</dt> 
 
<dt>What if the resource is a 900 gig file? You don't want to download that.</dt> 
 
<dt>What if the page title isn't in a title tag, but is buried in the HTML somewhere?</dt> 
 
<dt>What if the resource is an MP3 file, or a word document or something?</dt> 
 
<dt>...</dt> 

</dl>
<p>So, let's solve these issues once.</p> <h2>METHODS</h2>
<p>only one, the title(url) method. Call it with an url, get the title if possible, undef if it wasn't. Very simple.</p> <h2>SEE ALSO</h2>
<p>WWW::GetPageTitle - similar this module, but just handles web pages. The author of that module suggests you should use &quot;URI::Title&quot;.</p> <h2>NOTES</h2>
<p>Embedded title metadata of png files can be extracted if you have installed either Image::ExifTool or Image::PNG::Libpng.</p> <h2>TODO</h2>
<p>Many, many, many things. Still unimplemented:</p>
<dl> 
<dt>Get titles of MP3 files, Word Docs, PDFs, etc.</dt> 
 
<dt>Configurable.. well, anything, in fact. Timeout would be a good start.</dt> 
 
<dt>Better error reporting.</dt> 

</dl> <h2>AUTHORS</h2>
<p>Tom Insam &lt;tom@jerakeen.org&gt;, original author, 2004-2012.</p>
<p>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;, maintainer, 2014.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 Tom Insam.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>Invented because of a conversation with rjp, who contributed some eyeball-melting and as-yet-unused code to get titles from MP3s and PDFs, and hex, who has also solved the problem, and got bits done in a nicer way than I did.</p>
