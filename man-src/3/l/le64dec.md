---
title: "le64dec(3)"
name: "le64dec"
section: "3"
letter: "l"
url: "/docs/linux/man/3-le64dec/"
description: "be16enc, be16dec, be32enc, be32dec, be64enc, be64dec, le16enc, le16dec, le32enc, le32dec, le64enc, le64dec – byte order operations"
---

<p><code>be16enc</code>, <code>be16dec</code>, <code>be32enc</code>, <code>be32dec</code>, <code>be64enc</code>, <code>be64dec</code>, <code>le16enc</code>, <code>le16dec</code>, <code>le32enc</code>, <code>le32dec</code>, <code>le64enc</code>, <code>le64dec</code> – byte order operations</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/endian.h&gt; (See libbsd(7) for include usage.)
uint16_t
be16dec(const void *);
uint32_t
be32dec(const void *);
uint64_t
be64dec(const void *);
uint16_t
le16dec(const void *);
uint32_t
le32dec(const void *);
uint64_t
le64dec(const void *);
void
be16enc(void *, uint16_t);
void
be32enc(void *, uint32_t);
void
be64enc(void *, uint64_t);
void
le16enc(void *, uint16_t);
void
le32enc(void *, uint32_t);
void
le64enc(void *, uint64_t);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>be16enc</code>(), <code>be16dec</code>(), <code>be32enc</code>(), <code>be32dec</code>(), <code>be64enc</code>(), <code>be64dec</code>(), <code>le16enc</code>(), <code>le16dec</code>(), <code>le32enc</code>(), <code>le32dec</code>(), <code>le64enc</code>(), and <code>le64dec</code>() functions encode and decode integers to/from byte strings on any alignment in big/little endian format.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-byteorder/">byteorder</a>(3)</p> <h2>HISTORY</h2>
<p>The encode/decode functions first appeared in FreeBSD 5.1.</p>
