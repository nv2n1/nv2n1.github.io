---

title: "ldns_zone_push_rr_list(3)"
name: "ldns_zone_push_rr_list"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_zone_push_rr_list/"
description: "ldns_zone_push_rr, ldns_zone_push_rr_list – add rr's to a ldns_zone"
---

<p>ldns_zone_push_rr, ldns_zone_push_rr_list – add rr's to a ldns_zone</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
bool ldns_zone_push_rr(ldns_zone *z, ldns_rr *rr);
bool ldns_zone_push_rr_list(ldns_zone *z, const ldns_rr_list *list);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_zone_push_rr</i>() push an single rr to a zone structure. This function use pointer copying, so the rr_list structure inside z is modified! <br/> <b>z</b>: the zone to add to <br/> <b>rr</b>: the rr to add <br/> Returns a true on success otherwise false</p>
<p><i>ldns_zone_push_rr_list</i>() push an rrlist to a zone structure. This function use pointer copying, so the rr_list structure inside z is modified! <br/> <b>z</b>: the zone to add to <br/> <b>list</b>: the list to add <br/> Returns a true on success otherwise false</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_zone</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
