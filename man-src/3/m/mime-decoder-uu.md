---
title: "MIME::Decoder::UU(3)"
name: "mime-decoder-uu"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-decoder-uu/"
description: "MIME::Decoder::UU – decode a \"uuencoded\" stream"
---

<p>MIME::Decoder::UU – decode a &quot;uuencoded&quot; stream</p> <h2>SYNOPSIS</h2>
<p>A generic decoder object; see MIME::Decoder for usage.</p><p>Also supports a preamble() method to recover text before the uuencoded portion of the stream.</p><h2>DESCRIPTION</h2>
<p>A MIME::Decoder subclass for a nonstandard encoding whereby data are uuencoded. Common non-standard MIME encodings for this:</p>

<pre>    x-uu
    x-uuencode
</pre> <h2>SEE ALSO</h2>
<p>MIME::Decoder</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p>
<p>UU-decoding code lifted from &quot;uuexplode&quot;, a Perl script by an unknown author...</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
