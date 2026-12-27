---
title: "ldns_axfr_complete(3)"
name: "ldns_axfr_complete"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_axfr_complete/"
description: "ldns_axfr_start, ldns_axfr_next, ldns_axfr_abort, ldns_axfr_complete, ldns_axfr_last_pkt – functions for full zone transfer"
---

<p>ldns_axfr_start, ldns_axfr_next, ldns_axfr_abort, ldns_axfr_complete, ldns_axfr_last_pkt – functions for full zone transfer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_axfr_start();
ldns_rr* ldns_axfr_next(ldns_resolver *resolver);
void ldns_axfr_abort(ldns_resolver *resolver);
bool ldns_axfr_complete(const ldns_resolver *resolver);
ldns_pkt* ldns_axfr_last_pkt(const ldns_resolver *res);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_axfr_start</i>()</p>
<p><i>ldns_axfr_next</i>() Get the next stream of RRs in a AXFR <br/> <b>resolver</b>: the resolver to use. First ldns_axfr_start() must be called <br/> Returns ldns_rr the next RR from the AXFR stream After you get this returned RR (not NULL: on error), then check if ldns_axfr_complete() is true to see if the zone transfer has completed.</p>
<p><i>ldns_axfr_abort</i>() Abort a transfer that is in progress <br/> <b>resolver</b>: the resolver that is used</p>
<p><i>ldns_axfr_complete</i>() Returns true if the axfr transfer has completed (i.e. 2 SOA RRs and no errors were encountered <br/> <b>resolver</b>: the resolver that is used <br/> Returns bool true if axfr transfer was completed without error</p>
<p><i>ldns_axfr_last_pkt</i>() Returns a pointer to the last ldns_pkt that was sent by the server in the AXFR transfer usable for instance to get the error code on failure <br/> <b>res</b>: the resolver that was used in the axfr transfer <br/> Returns ldns_pkt the last packet sent</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
