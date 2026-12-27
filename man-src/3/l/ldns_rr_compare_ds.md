---

title: "ldns_rr_compare_ds(3)"
name: "ldns_rr_compare_ds"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_compare_ds/"
description: "ldns_rr_compare, ldns_rr_compare_ds – compare a ldns_rr"
---

<p>ldns_rr_compare, ldns_rr_compare_ds – compare a ldns_rr</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
int ldns_rr_compare(const ldns_rr *rr1, const ldns_rr *rr2);
bool ldns_rr_compare_ds(const ldns_rr *rr1, const ldns_rr *rr2);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_compare</i>() compares two rrs. The TTL is not looked at. <br/> <b>rr1</b>: the first one <br/> <b>rr2</b>: the second one <br/> Returns 0 if equal -1 if rr1 comes before rr2 +1 if rr2 comes before rr1</p>
<p><i>ldns_rr_compare_ds</i>() returns true of the given rr's are equal. Also returns true if one record is a DS that represents the same DNSKEY record as the other record <br/> <b>rr1</b>: the first rr <br/> <b>rr2</b>: the second rr <br/> Returns true if equal otherwise false</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
