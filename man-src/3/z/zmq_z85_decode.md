---
title: "zmq_z85_decode(3)"
name: "zmq_z85_decode"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_z85_decode/"
description: "zmq_z85_decode – decode a binary key from Z85 printable text"
---

<p>zmq_z85_decode – decode a binary key from Z85 printable text</p> <h2>SYNOPSIS</h2>
<pre><code>uint8_t *zmq_z85_decode (uint8_t *dest, const char
    *string);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_z85_decode()</i> function shall decode <i>string</i> into <i>dest</i>. The length of <i>string</i> shall be divisible by 5. <i>dest</i> must be large enough for the decoded value (0.8 x strlen (string)).</p>
<p>The encoding shall follow the ZMQ RFC 32 specification.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_z85_decode()</i> function shall return <i>dest</i> if successful, else it shall return NULL.</p> <h2>EXAMPLE</h2>
<p><b>Decoding a CURVE key</b>.</p>
 <pre>const char decoded [] = &quot;rq:rM&gt;}U?@Lns47E1%kR.o@n%FcmmsL/@{H8]yf7&quot;;
uint8_t public_key [32];
zmq_z85_decode (public_key, decoded);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_z85_decode/">zmq_z85_decode</a></b>(3) <b><a href="/docs/linux/man/3-zmq_curve_keypair/">zmq_curve_keypair</a></b>(3) <b>zmq_curve_public</b>(3) <b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
