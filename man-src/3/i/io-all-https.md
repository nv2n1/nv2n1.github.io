---
title: "IO::All::HTTPS(3)"
name: "io-all-https"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-all-https/"
description: "IO::All::HTTPS – Extends IO::All for HTTPS URLs"
---

<p>IO::All::HTTPS – Extends IO::All for HTTPS URLs</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::All;
    $content &lt; io('https://example.org');   # GET webpage
    # two ways of getting a page with a password:
    $content &lt; io('https://me:secret@example.org');
    $content &lt; io('https://example.org')-&gt;user('me')-&gt;password('secret');</code></pre><h2>DESCRIPTION</h2>
<p>This module extends IO::All for dealing with HTTPS URLs. Note that you don't need to use it explicitly, as it is autoloaded by IO::All whenever it sees something that looks like an HTTPS URL.</p>
<p>The SYNOPSIS shows some simple typical examples, but there are many other interesting combinations with other IO::All features! For example, you can get an HTTPS URL and write the content to a socket, or to an FTP URL, of to a DBM file.</p> <h2>METHODS</h2>
<p>This is a subclass of IO::All::LWP. The only new method is &quot;https&quot;, which can be used to create a blank IO::All::HTTPS object; or it can also take an HTTPS URL as a parameter. Note that in most cases it is simpler just to call io('https://example.com'), which calls the &quot;https&quot; method automatically.</p> <h2>OPERATOR OVERLOADING</h2>
<p>The same operators from IO::All may be used. &lt; GETs an HTTPS URL; &gt; PUTs to an HTTPS URL.</p> <h2>SEE ALSO</h2>
<p>IO::All, IO::All::LWP, LWP.</p> <h2>AUTHORS</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt; and Brian Ingerson &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007. Ivan Tubert-Brohman and Brian Ingerson. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
