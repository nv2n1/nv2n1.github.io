---

title: "ldns_rr_push_rdf(3)"
name: "ldns_rr_push_rdf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_push_rdf/"
description: "ldns_rr_push_rdf, ldns_rr_pop_rdf – push and pop rdata fields"
---

<p>ldns_rr_push_rdf, ldns_rr_pop_rdf – push and pop rdata fields</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
bool ldns_rr_push_rdf(ldns_rr *rr, const ldns_rdf *f);
ldns_rdf* ldns_rr_pop_rdf(ldns_rr *rr);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_push_rdf</i>() sets rd_field member, it will be placed in the next available spot. <br/> <b>*rr</b>: rr to operate on <br/> <b>*f</b>: the data field member to set <br/> Returns bool</p>
<p><i>ldns_rr_pop_rdf</i>() removes a rd_field member, it will be popped from the last position. <br/> <b>*rr</b>: rr to operate on <br/> Returns rdf which was popped (null if nothing)</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
