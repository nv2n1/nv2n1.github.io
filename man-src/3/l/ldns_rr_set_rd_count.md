---

title: "ldns_rr_set_rd_count(3)"
name: "ldns_rr_set_rd_count"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_set_rd_count/"
description: "ldns_rr_set_owner, ldns_rr_set_ttl, ldns_rr_set_type, ldns_rr_set_rd_count, ldns_rr_set_class, ldns_rr_set_rdf – set ldns_rr attributes"
---

<p>ldns_rr_set_owner, ldns_rr_set_ttl, ldns_rr_set_type, ldns_rr_set_rd_count, ldns_rr_set_class, ldns_rr_set_rdf – set ldns_rr attributes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_rr_set_owner(ldns_rr *rr, ldns_rdf *owner);
void ldns_rr_set_ttl(ldns_rr *rr, uint32_t ttl);
void ldns_rr_set_type(ldns_rr *rr, ldns_rr_type rr_type);
void ldns_rr_set_rd_count(ldns_rr *rr, size_t count);
void ldns_rr_set_class(ldns_rr *rr, ldns_rr_class rr_class);
ldns_rdf* ldns_rr_set_rdf(ldns_rr *rr, const ldns_rdf *f, size_t position);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_set_owner</i>() sets the owner in the rr structure. <br/> <b>*rr</b>: rr to operate on <br/> <b>*owner</b>: set to this owner <br/> Returns void</p>
<p><i>ldns_rr_set_ttl</i>() sets the ttl in the rr structure. <br/> <b>*rr</b>: rr to operate on <br/> <b>ttl</b>: set to this ttl <br/> Returns void</p>
<p><i>ldns_rr_set_type</i>() sets the type in the rr. <br/> <b>*rr</b>: rr to operate on <br/> <b>rr_type</b>: set to this type <br/> Returns void</p>
<p><i>ldns_rr_set_rd_count</i>() sets the rd_count in the rr. <br/> <b>*rr</b>: rr to operate on <br/> <b>count</b>: set to this count <br/> Returns void</p>
<p><i>ldns_rr_set_class</i>() sets the class in the rr. <br/> <b>*rr</b>: rr to operate on <br/> <b>rr_class</b>: set to this class <br/> Returns void</p>
<p><i>ldns_rr_set_rdf</i>() sets a rdf member, it will be set on the position given. The old value is returned, like pop. <br/> <b>*rr</b>: the rr to operate on <br/> <b>*f</b>: the rdf to set <br/> <b>position</b>: the position the set the rdf <br/> Returns the old value in the rr, NULL on failure</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
