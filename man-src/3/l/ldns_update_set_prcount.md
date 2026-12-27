---

title: "ldns_update_set_prcount(3)"
name: "ldns_update_set_prcount"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_update_set_prcount/"
description: "ldns_update_set_zocount, ldns_update_set_prcount, ldns_update_set_upcount, ldns_update_set_adcount – set the update packet counters"
---

<p>ldns_update_set_zocount, ldns_update_set_prcount, ldns_update_set_upcount, ldns_update_set_adcount – set the update packet counters</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_update_set_zocount();
void ldns_update_set_prcount(ldns_pkt *p, uint16_t c);
void ldns_update_set_upcount(ldns_pkt *p, uint16_t c);
void ldns_update_set_adcount(ldns_pkt *p, uint16_t c);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_update_set_zocount</i>()</p>
<p><i>ldns_update_set_prcount</i>() Set the pr count <br/> <b>p</b>: the packet <br/> <b>c</b>: the pr count to set</p>
<p><i>ldns_update_set_upcount</i>() Set the up count <br/> <b>p</b>: the packet <br/> <b>c</b>: the up count to set</p>
<p><i>ldns_update_set_adcount</i>() Set the ad count <br/> <b>p</b>: the packet <br/> <b>c</b>: the ad count to set</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_update_pkt_new</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
