---
title: "MIME::Decoder::Binary(3)"
name: "mime-decoder-binary"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-decoder-binary/"
description: "MIME::Decoder::Binary – perform no encoding/decoding"
---

<p>MIME::Decoder::Binary – perform no encoding/decoding</p> <h2>SYNOPSIS</h2>
<pre><code>A generic decoder object; see MIME::Decoder for usage.</code></pre><h2>DESCRIPTION</h2>
<p>A MIME::Decoder subclass for the &quot;binary&quot; encoding (in other words, no encoding).</p>
<p>The &quot;binary&quot; decoder is a special case, since it's ill-advised to read the input line-by-line: after all, an uncompressed image file might conceivably have loooooooooong stretches of bytes without a &quot;\n&quot; among them, and we don't want to risk blowing out our core. So, we read-and-write fixed-size chunks.</p>
<p>Both the <b>encoder</b> and <b>decoder</b> do a simple pass-through of the data from input to output.</p> <h2>SEE ALSO</h2>
<p>MIME::Decoder</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
