---
title: "IO::All::FTP(3)"
name: "io-all-ftp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-all-ftp/"
description: "IO::All::FTP – Extends IO::All to FTP URLs"
---

<p>IO::All::FTP – Extends IO::All to FTP URLs</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::All;
    "hello world\n" &gt; io('ftp://localhost/test/x');  # save to FTP
    io('ftp//example.org/pub/xyz') &gt; io('xyz');      # GET to file
    # two ways of getting a file with a password:
    $content &lt; io('ftp://me:secret@example.org/xyz');
    $content &lt; io('ftp://example.org/xyz')-&gt;user('me')-&gt;password('secret');</code></pre><h2>DESCRIPTION</h2>
<p>This module extends IO::All for dealing with FTP URLs. Note that you don't need to use it explicitly, as it is autoloaded by IO::All whenever it sees something that looks like an FTP URL.</p> <h2>METHODS</h2>
<p>This is a subclass of IO::All::LWP. The only new method is &quot;ftp&quot;, which can be used to create a blank IO::All::FTP object; or it can also take an FTP URL as a parameter. Note that in most cases it is simpler just to call io('ftp//example.com'), which calls the &quot;ftp&quot; method automatically.</p> <h2>OPERATOR OVERLOADING</h2>
<p>The same operators from IO::All may be used. &lt; GETs an FTP URL; &gt; PUTs to an FTP URL.</p> <h2>SEE ALSO</h2>
<p>IO::All::LWP, IO::All, LWP.</p> <h2>AUTHORS</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt; and Brian Ingerson &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007. Ivan Tubert-Brohman and Brian Ingerson. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
