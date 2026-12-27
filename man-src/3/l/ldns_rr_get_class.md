---

title: "ldns_rr_get_class(3)"
name: "ldns_rr_get_class"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_get_class/"
description: "ldns_rr_rdf, ldns_rr_owner, ldns_rr_rd_count, ldns_rr_ttl, ldns_rr_get_class – access rdata fields on ldns_rr"
---

<p>ldns_rr_rdf, ldns_rr_owner, ldns_rr_rd_count, ldns_rr_ttl, ldns_rr_get_class – access rdata fields on ldns_rr</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_rr_rdf(const ldns_rr *rr, size_t nr);
ldns_rdf* ldns_rr_owner(const ldns_rr *rr);
size_t ldns_rr_rd_count(const ldns_rr *rr);
uint32_t ldns_rr_ttl(const ldns_rr *rr);
ldns_rr_class ldns_rr_get_class(const ldns_rr *rr);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_rdf</i>() returns the rdata field member counter. <br/> <b>*rr</b>: rr to operate on <br/> <b>nr</b>: the number of the rdf to return <br/> Returns ldns_rdf *</p>
<p><i>ldns_rr_owner</i>() returns the owner name of an rr structure. <br/> <b>*rr</b>: rr to operate on <br/> Returns ldns_rdf *</p>
<p><i>ldns_rr_rd_count</i>() returns the rd_count of an rr structure. <br/> <b>*rr</b>: the rr to read from <br/> Returns the rd count of the rr</p>
<p><i>ldns_rr_ttl</i>() returns the ttl of an rr structure. <br/> <b>*rr</b>: the rr to read from <br/> Returns the ttl of the rr</p>
<p><i>ldns_rr_get_class</i>() returns the class of the rr. <br/> <b>*rr</b>: the rr to read from <br/> Returns the class of the rr</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
