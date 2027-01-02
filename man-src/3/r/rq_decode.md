---
title: "rq_decode(3)"
name: "rq_decode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rq_decode/"
description: "rq_decode – decode RaptorQ block"
---

<p>rq_decode – decode RaptorQ block</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lcrq.h&gt;
int rq_decode(rq_t *rq, uint8_t *dec, uint8_t *enc, uint32_t ESI[], uint32_t nesi);</code></pre><p>Compile and link with -llcrq.</p><h2>DESCRIPTION</h2>
<p>Decodes a RaptorQ block using a variation of the method described in 5.4.2 of RFC6330.</p>
<p><i>rq</i> must be a pointer to valid rq_t context.</p>
<p><i>dec</i> must be a pointer to a buffer of at least T x K bytes. The decoded data will be written to this buffer.</p>
<p><i>enc</i> a pointer to the encoded block.</p>
<p><i>ESI[]</i> ESI index. This is an array of ESIs in the same order as the encoding symbols in <i>enc</i></p>
<p><i>nesi</i> The Loch Ness Monster. Or the number of decoding symbols. Preferably the latter.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. If decoding fails, the function returns -1.</p> <h2>EXAMPLE</h2>
<pre>/* symbols are received into enc, with their respective ESIs written to ESI
 * OH is the number of extra (overhead) symbols in addition to the
 * required K' (KP) symbols.
 * Now we can decode the object into the pre-allocated buffer dec.
 */
for (uint8_t sbn = 0; sbn &lt; rq_Z(rq); sbn++) {
	rq_decode(rq, dec, enc[sbn], ESI[sbn], KP + OH);
}
</pre> <h2>SEE ALSO</h2>
<p><b>rq_init</b>(3), <b>rq_free</b>(3), <b>rq_encode</b>(3), <b>rq_symbol</b>(3), <b>lcrq</b>(7)</p>
