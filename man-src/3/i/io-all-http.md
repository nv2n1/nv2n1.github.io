---
title: "IO::All::HTTP(3)"
name: "io-all-http"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-all-http/"
description: "IO::All::LWP – Extends IO::All to HTTP URLs"
---

<p>IO::All::LWP – Extends IO::All to HTTP URLs</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::All;
    $content &lt; io('http://example.org');             # GET webpage into scalar
    io('http://example.org') &gt; io('index.html');     # GET to file
    "hello\n" &gt; io('http://example.org/index.html'); # PUT webpage
    # two ways of getting a page with a password:
    $content &lt; io('http://me:secret@example.org');
    $content &lt; io('http://example.org')-&gt;user('me')-&gt;password('secret');</code></pre><h2>DESCRIPTION</h2>
<p>This module extends IO::All for dealing with HTTP URLs. Note that you don't need to use it explicitly, as it is autoloaded by IO::All whenever it sees something that looks like an HTTP URL.</p>
<p>The SYNOPSIS shows some simple typical examples, but there are many other interesting combinations with other IO::All features! For example, you can get an HTTP URL and write the content to a socket, or to an FTP URL, of to a DBM file.</p> <h2>METHODS</h2>
<p>This is a subclass of IO::All::LWP. The only new method is &quot;http&quot;, which can be used to create a blank IO::All::HTTP object; or it can also take an HTTP URL as a parameter. Note that in most cases it is simpler just to call io('http://example.com'), which calls the &quot;http&quot; method automatically.</p> <h2>OPERATOR OVERLOADING</h2>
<p>The same operators from IO::All may be used. &lt; GETs an HTTP URL; &gt; PUTs to an HTTP URL.</p> <h2>SEE ALSO</h2>
<p>IO::All, IO::All::LWP, LWP.</p> <h2>AUTHORS</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt; and Brian Ingerson &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007. Ivan Tubert-Brohman and Brian Ingerson. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
