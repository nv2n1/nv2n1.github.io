---

title: "ldns_dname_interval(3)"
name: "ldns_dname_interval"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dname_interval/"
description: "ldns_dname_compare, ldns_dname_interval – compare two dnames"
---

<p>ldns_dname_compare, ldns_dname_interval – compare two dnames</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
int ldns_dname_compare(const ldns_rdf *dname1, const ldns_rdf *dname2);
int ldns_dname_interval(const ldns_rdf *prev, const ldns_rdf *middle, const ldns_rdf *next);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dname_compare</i>() Compares the two dname rdf's according to the algorithm for ordering in RFC4034 Section 6. <br/> <b>dname1</b>: First dname rdf to compare <br/> <b>dname2</b>: Second dname rdf to compare <br/> Returns -1 if dname1 comes before dname2, 1 if dname1 comes after dname2, and 0 if they are equal.</p>
<p><i>ldns_dname_interval</i>() check if middle lays in the interval defined by prev and next prev &lt;= middle &lt; next. This is useful for nsec checking <br/> <b>prev</b>: the previous dname <br/> <b>middle</b>: the dname to check <br/> <b>next</b>: the next dname return 0 on error or unknown, -1 when middle is in the interval, +1 when not</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dname_is_subdomain</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
