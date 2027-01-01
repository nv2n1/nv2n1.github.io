---
title: "MIME::Decoder::QuotedPrint(3)"
name: "mime-decoder-quotedprint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-decoder-quotedprint/"
description: "MIME::Decoder::QuotedPrint – encode/decode a \"quoted-printable\" stream"
---

<p>MIME::Decoder::QuotedPrint – encode/decode a &quot;quoted-printable&quot; stream</p> <h2>SYNOPSIS</h2>
<pre><code>A generic decoder object; see MIME::Decoder for usage.</code></pre><h2>DESCRIPTION</h2>
<p>A MIME::Decoder subclass for the &quot;quoted-printable&quot; encoding. The name was chosen to jibe with the pre-existing MIME::QuotedPrint utility package, which this class actually uses to translate each line.</p>
<ul> <li>The <b>decoder</b> does a line-by-line translation from input to output.</li> <li>The <b>encoder</b> does a line-by-line translation, breaking lines so that they fall under the standard 76-character limit for this encoding.</li>
</ul>
<p><b>Note:</b> just like MIME::QuotedPrint, we currently use the native &quot;\n&quot; for line breaks, and not &quot;CRLF&quot;. This may need to change in future versions.</p> <h2>SEE ALSO</h2>
<p>MIME::Decoder</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
