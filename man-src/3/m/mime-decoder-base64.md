---
title: "MIME::Decoder::Base64(3)"
name: "mime-decoder-base64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-decoder-base64/"
description: "MIME::Decoder::Base64 – encode/decode a \"base64\" stream"
---

<p>MIME::Decoder::Base64 – encode/decode a &quot;base64&quot; stream</p> <h2>SYNOPSIS</h2>
<pre><code>A generic decoder object; see MIME::Decoder for usage.</code></pre><h2>DESCRIPTION</h2>
<p>A MIME::Decoder subclass for the &quot;base64&quot; encoding. The name was chosen to jibe with the pre-existing MIME::Base64 utility package, which this class actually uses to translate each chunk.</p>
<ul> <li>When <b>decoding</b>, the input is read one line at a time. The input accumulates in an internal buffer, which is decoded in multiple-of-4-sized chunks (plus a possible &quot;leftover&quot; input chunk, of course).</li> <li>When <b>encoding</b>, the input is read 6840 (120 * 57) bytes at a time. Each section of 57 bytes is encoded as a line containing 76 Base64 characters.</li>
</ul> <h2>SEE ALSO</h2>
<p>MIME::Decoder</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
