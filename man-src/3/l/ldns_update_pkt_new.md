---

title: "ldns_update_pkt_new(3)"
name: "ldns_update_pkt_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_update_pkt_new/"
description: "ldns_update_pkt_new – create an update packet"
---

<p>ldns_update_pkt_new – create an update packet</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_pkt* ldns_update_pkt_new(ldns_rdf *zone_rdf, ldns_rr_class clas, const ldns_rr_list *pr_rrlist, const ldns_rr_list *up_rrlist, const ldns_rr_list *ad_rrlist);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_update_pkt_new</i>() create an update packet from zone name, class and the rr lists <br/> <b>zone_rdf</b>: name of the zone The returned packet will take ownership of zone_rdf, so the caller should not free it <br/> <b>clas</b>: zone class <br/> <b>pr_rrlist</b>: list of Prerequisite Section RRs <br/> <b>up_rrlist</b>: list of Updates Section RRs <br/> <b>ad_rrlist</b>: list of Additional Data Section RRs (currently unused) <br/> Returns the new packet</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_update_pkt_tsig_add</i>, <i>ldns_update_pkt_tsig_add</i>, <i>ldns_update_zocount</i>, <i>ldns_update_prcount</i>, <i>ldns_update_upcount</i>, <i>ldns_update_adcount</i>, <i>ldns_update_set_zocount</i>, <i>ldns_update_set_prcount</i>, <i>ldns_update_set_upcount</i>, <i>ldns_update_set_adcount</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
