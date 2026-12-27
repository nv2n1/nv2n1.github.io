---

title: "ldns_update_adcount(3)"
name: "ldns_update_adcount"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_update_adcount/"
description: "ldns_update_zocount, ldns_update_prcount, ldns_update_upcount, ldns_update_adcount – return update packet counters"
---

<p>ldns_update_zocount, ldns_update_prcount, ldns_update_upcount, ldns_update_adcount – return update packet counters</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
uint16_t ldns_update_zocount(const ldns_pkt *p);
uint16_t ldns_update_prcount(const ldns_pkt *p);
uint16_t ldns_update_upcount(const ldns_pkt *p);
ldns_update_adcount();</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_update_zocount</i>() Get the zo count <br/> <b>p</b>: the packet <br/> Returns the zo count</p>
<p><i>ldns_update_prcount</i>() Get the zo count <br/> <b>p</b>: the packet <br/> Returns the pr count</p>
<p><i>ldns_update_upcount</i>() Get the zo count <br/> <b>p</b>: the packet <br/> Returns the up count</p>
<p><i>ldns_update_adcount</i>()</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_update_pkt_new</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
