---

title: "ldns_dname_label_count(3)"
name: "ldns_dname_label_count"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dname_label_count/"
description: "ldns_dname_left_chop, ldns_dname_label_count – dname label functions"
---

<p>ldns_dname_left_chop, ldns_dname_label_count – dname label functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_dname_left_chop(const ldns_rdf *d);
uint8_t ldns_dname_label_count(const ldns_rdf *r);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dname_left_chop</i>() chop one label off the left side of a dname. so wwww.nlnetlabs.nl, becomes nlnetlabs.nl This new name is a clone and must be freed with ldns_deep_free() <br/> <b>d</b>: the dname to chop <br/> Returns the remaining dname</p>
<p><i>ldns_dname_label_count</i>() count the number of labels inside a LDNS_RDF_DNAME type rdf. <br/> <b>*r</b>: the rdf <br/> Returns the number of labels</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
