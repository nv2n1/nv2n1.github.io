---
title: "tlv_decode(3)"
name: "tlv_decode"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlv_decode/"
description: "tlv_encode, tlv_decode – TLV Manipulation Functions"
---

<p><code>tlv_encode</code>, <code>tlv_decode</code> – TLV Manipulation Functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
uint8_t *
tlv_encode(const uint8_t type, const uint8_t *istream, uint16_t isize, size_t *osize);
uint8_t *
tlv_decode(const uint8_t *istream, uint8_t *type, uint16_t *size);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tlv_encode</code>() and <code>tlv_decode</code>() functions are helpers to manipulate TLV (Text-Length-Value) data.</p>
<p>The <code>tlv_encode</code>() function converts the <var>isize</var> bytes long <var>istream</var> message into a TLV stream of type <var>type</var> and set the value of <var>osize</var> to the length of the returned stream.</p>
<p>The <code>tlv_decode</code>() function converts the <var>istream</var> TLV stream and set the <var>type</var> argument according to the type of the stream, and set the <var>size</var> argument to the length of the returned stream.</p> <h2>RETURN VALUES</h2>
<p>Both functions return memory allocated using <a href="/docs/linux/man/3-malloc/">malloc</a>(3) which should be reclaimed using <a href="/docs/linux/man/3-free/">free</a>(3) after usage.</p> <h2>SEE ALSO</h2>
<p>freefare(3), <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-free/">free</a>(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@blogreen.org⟩ <br/> Romuald Conty ⟨romuald@libnfc.org⟩</p>
