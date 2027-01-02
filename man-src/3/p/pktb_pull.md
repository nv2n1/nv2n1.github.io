---
title: "pktb_pull(3)"
name: "pktb_pull"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pktb_pull/"
description: "uselessfns – Internal functions"
---

<p>uselessfns – Internal functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void pktb_push (struct pkt_buff *pktb, unsigned int len)
void pktb_pull (struct pkt_buff *pktb, unsigned int len)
void pktb_put (struct pkt_buff *pktb, unsigned int len)
void pktb_trim (struct pkt_buff *pktb, unsigned int len)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p>Do not use these functions. Instead, always use the mangle function appropriate to the level at which you are working.
<br/>
<b>pktb_mangle()</b> uses all the below functions except <i>pktb_pull</i>, which is not used by anything.</p> <h2>Function Documentation</h2> <h3>void pktb_pull (struct pkt_buff * pktb, unsigned int len)</h3>
<p>pktb_pull - increment pointer to packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer
<br/>
<i>len</i> Number of bytes to add to packet start address</p>
<p>Definition at line <b>178</b> of file <b>pktbuff.c</b>.</p> <h3>void pktb_push (struct pkt_buff * pktb, unsigned int len)</h3>
<p>pktb_push - decrement pointer to packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer
<br/>
<i>len</i> Number of bytes to subtract from packet start address</p>
<p>Definition at line <b>166</b> of file <b>pktbuff.c</b>.</p> <h3>void pktb_put (struct pkt_buff * pktb, unsigned int len)</h3>
<p>pktb_put - add extra bytes to the tail of the packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer
<br/>
<i>len</i> Number of bytes to add to packet tail (and length)</p>
<p>Definition at line <b>190</b> of file <b>pktbuff.c</b>.</p> <h3>void pktb_trim (struct pkt_buff * pktb, unsigned int len)</h3>
<p>pktb_trim - set new length for this packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer
<br/>
<i>len</i> New packet length (tail is adjusted to reflect this)</p>
<p>Definition at line <b>201</b> of file <b>pktbuff.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
