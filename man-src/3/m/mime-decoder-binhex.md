---
title: "MIME::Decoder::BinHex(3)"
name: "mime-decoder-binhex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-decoder-binhex/"
description: "MIME::Decoder::BinHex – decode a \"binhex\" stream"
---

<p>MIME::Decoder::BinHex – decode a &quot;binhex&quot; stream</p> <h2>SYNOPSIS</h2>
<p>A generic decoder object; see MIME::Decoder for usage.</p><p>Also supports a preamble() method to recover text before the binhexed portion of the stream.</p><h2>DESCRIPTION</h2>
<p>A MIME::Decoder subclass for a nonstandard encoding whereby data are binhex-encoded. Common non-standard MIME encodings for this:</p>

<pre>    x-uu
    x-uuencode
</pre> <h2>SEE ALSO</h2>
<p>MIME::Decoder</p> <h2>AUTHOR</h2>
<p>Julian Field (<i>mailscanner@ecs.soton.ac.uk</i>).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
