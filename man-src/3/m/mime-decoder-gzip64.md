---
title: "MIME::Decoder::Gzip64(3)"
name: "mime-decoder-gzip64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-decoder-gzip64/"
description: "MIME::Decoder::Gzip64 – decode a \"base64\" gzip stream"
---

<p>MIME::Decoder::Gzip64 – decode a &quot;base64&quot; gzip stream</p> <h2>SYNOPSIS</h2>
<pre><code>A generic decoder object; see MIME::Decoder for usage.</code></pre><h2>DESCRIPTION</h2>
<p>A MIME::Decoder::Base64 subclass for a nonstandard encoding whereby data are gzipped, then the gzipped file is base64-encoded. Common non-standard MIME encodings for this:</p>

<pre>    x-gzip64
</pre>
<p>Since this class relies on external programs which may not exist on your machine, MIME-tools does not &quot;install&quot; it by default. To use it, you need to say in your main program:</p>

<pre>    install MIME::Decoder::Gzip64 'x-gzip64';
</pre>
<p>Note: if this class isn't working for you, you may need to change the commands it runs. In your main program, you can do so by setting up the two commands which handle the compression/decompression.</p>

<pre>    use MIME::Decoder::Gzip64;
    $MIME::Decoder::Gzip64::GZIP   = 'gzip -c';
    $MIME::Decoder::Gzip64::GUNZIP = 'gzip -d -c';
</pre> <h2>SEE ALSO</h2>
<p>MIME::Decoder</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
