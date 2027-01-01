---
title: "MIME::Decoder::NBit(3)"
name: "mime-decoder-nbit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-decoder-nbit/"
description: "MIME::Decoder::NBit – encode/decode a \"7bit\" or \"8bit\" stream"
---

<p>MIME::Decoder::NBit – encode/decode a &quot;7bit&quot; or &quot;8bit&quot; stream</p> <h2>SYNOPSIS</h2>
<pre><code>A generic decoder object; see MIME::Decoder for usage.</code></pre><h2>DESCRIPTION</h2>
<p>This is a MIME::Decoder subclass for the &quot;7bit&quot; and &quot;8bit&quot; content transfer encodings. These are not &quot;encodings&quot; per se: rather, they are simply assertions of the content of the message. From RFC-2045 Section 6.2.:</p>

<pre>   Three transformations are currently defined: identity, the &quot;quoted-
   printable&quot; encoding, and the &quot;base64&quot; encoding.  The domains are
   &quot;binary&quot;, &quot;8bit&quot; and &quot;7bit&quot;.
   The Content-Transfer-Encoding values &quot;7bit&quot;, &quot;8bit&quot;, and &quot;binary&quot; all
   mean that the identity (i.e. NO) encoding transformation has been
   performed.  As such, they serve simply as indicators of the domain of
   the body data, and provide useful information about the sort of
   encoding that might be needed for transmission in a given transport
   system.
</pre>
<p>In keeping with this: as of MIME-tools 4.x, <i>this class does no modification of its input when encoding;</i> all it does is attempt to <i>detect violations</i> of the 7bit/8bit assertion, and issue a warning (one per message) if any are found.</p> <h3>Legal 7bit data</h3>
<p>RFC-2045 Section 2.7 defines legal &quot;7bit&quot; data:</p>

<pre>   &quot;7bit data&quot; refers to data that is all represented as relatively
   short lines with 998 octets or less between CRLF line separation
   sequences [RFC-821].  No octets with decimal values greater than 127
   are allowed and neither are NULs (octets with decimal value 0).  CR
   (decimal value 13) and LF (decimal value 10) octets only occur as
   part of CRLF line separation sequences.
</pre> <h3>Legal 8bit data</h3>
<p>RFC-2045 Section 2.8 defines legal &quot;8bit&quot; data:</p>

<pre>   &quot;8bit data&quot; refers to data that is all represented as relatively
   short lines with 998 octets or less between CRLF line separation
   sequences [RFC-821]), but octets with decimal values greater than 127
   may be used.  As with &quot;7bit data&quot; CR and LF octets only occur as part
   of CRLF line separation sequences and no NULs are allowed.
</pre> <h3>How decoding is done</h3>
<p>The <b>decoder</b> does a line-by-line pass-through from input to output, leaving the data unchanged <i>except</i> that an end-of-line sequence of CRLF is converted to a newline &quot;\n&quot;. Given the line-oriented nature of 7bit and 8bit, this seems relatively sensible.</p> <h3>How encoding is done</h3>
<p>The <b>encoder</b> does a line-by-line pass-through from input to output, and simply attempts to <i>detect</i> violations of the &quot;7bit&quot;/&quot;8bit&quot; domain. The default action is to warn once per encoding if violations are detected; the warnings may be silenced with the QUIET configuration of MIME::Tools.</p> <h2>SEE ALSO</h2>
<p>MIME::Decoder</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
