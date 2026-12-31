---

title: "ieee1284_ecp_rev_to_fwd(3)"
name: "ieee1284_ecp_rev_to_fwd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_ecp_rev_to_fwd/"
description: "ieee1284_ecp_fwd_to_rev, ieee1284_ecp_rev_to_fwd – ECP direction switching"
---

<p>ieee1284_ecp_fwd_to_rev, ieee1284_ecp_rev_to_fwd – ECP direction switching</p> <h2>SYNOPSIS</h2>
<pre><code>int ieee1284_ecp_fwd_to_rev(struct parport *port);
int ieee1284_ecp_rev_to_fwd(struct parport *port);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to switch directions when in ECP mode. On negotiation to ECP mode the direction is forward (in other words, host-to-peripheral). Use <b>ieee1284_ecp_fwd_to_rev</b> to switch from forward to reverse, and <b>ieee1284_ecp_rev_to_fwd</b> to switch from reverse to forward.</p>
<p>They act on the parallel port associated with <i>port</i>, which must be claimed.</p> <h2>RETURN VALUE</h2>
<p><b>E1284_OK</b></p>
<p>Direction switched successfully.</p>
<p><b>E1284_NOTIMPL</b></p>
<p>The <i>port</i> lacks the required capability. This could be due to a limitation of this version of libieee1284, or a hardware limitation.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, perhaps the <i>port</i> is not claimed).</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
