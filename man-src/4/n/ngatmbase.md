---
title: "ngatmbase(4)"
name: "ngatmbase"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ngatmbase/"
description: "ngatmbase – netgraph ATM utility module"
---

<p><code>ngatmbase</code> – netgraph ATM utility module</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netnatm/unimsg.h&gt;
#include &lt;netgraph/atm/ngatmbase.h&gt;
struct mbuf *
uni_msg_pack_mbuf(struct uni_msg *msg, void *hdr, size_t len);
struct uni_msg *
uni_msg_alloc(size_t len);
struct uni_msg *
uni_msg_build(void *buf, ...);
void
uni_msg_destroy(struct uni_msg *msg);
int
uni_msg_unpack_mbuf(struct mbuf *m, struct uni_msg *msgp);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides utility functions for the handling of signalling messages to the NgATM modules.</p>
<p>The <code>uni_msg_pack_mbuf</code>() function packs a message into one or several <var>mbuf</var>s optionally prepending a header. The header is given by its address <var>hdr</var> and length <var>len</var>. If <var>hdr</var> is <code>NULL</code> or <var>len</var> equals 0, no header is prepended. Either <var>msg</var> or <var>hdr</var> may be <code>NULL</code> but not both. The <code>uni_msg_pack_mbuf</code>() function returns a pointer to the allocated <var>mbuf</var> chain or <code>NULL</code> in the case of an error.</p>
<p>The <code>uni_msg_alloc</code>() function allocates a new message with space for at least <var>len</var> bytes. In the case of an error <code>NULL</code> is returned.</p>
<p>The <code>uni_msg_build</code>() function constructs a message from pieces. Each piece is given by a pair of arguments, the first of type <var>void *</var> and the second a <var>size_t</var>. The list of pieces must be terminated by (<var>void *</var>)<code>NULL</code>.</p>
<p>The <code>uni_msg_destroy</code>() function destroys the messages and frees all the messages's memory.</p>
<p>The <code>uni_msg_unpack_mbuf</code>() function unpacks an <var>mbuf</var> chain info a <var>uni_msg</var>. A pointer to the newly allocated message is stored in <var>msgp</var> and 0 is returned. In the case of an error (either when no packet header is found in the first mbuf or memory cannot be allocated) the function returns an appropriate error code.</p> <h2>SEE ALSO</h2>
<p>ng_ccatm(4), ng_sscfu(4), ng_sscop(4), ng_uni(4)</p> <h2>AUTHORS</h2>
<p>Harti Brandt &lt;<a href="mailto:harti@FreeBSD.org">harti@FreeBSD.org</a>&gt;</p>
