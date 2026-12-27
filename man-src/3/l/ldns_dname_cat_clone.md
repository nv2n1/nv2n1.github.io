---

title: "ldns_dname_cat_clone(3)"
name: "ldns_dname_cat_clone"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dname_cat_clone/"
description: "ldns_dname_cat_clone, ldns_dname_cat – concatenate two dnames"
---

<p>ldns_dname_cat_clone, ldns_dname_cat – concatenate two dnames</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_dname_cat_clone(const ldns_rdf *rd1, const ldns_rdf *rd2);
ldns_status ldns_dname_cat(ldns_rdf *rd1, const ldns_rdf *rd2);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dname_cat_clone</i>() concatenates two dnames together <br/> <b>rd1</b>: the leftside <br/> <b>rd2</b>: the rightside <br/> Returns a new rdf with leftside/rightside</p>
<p><i>ldns_dname_cat</i>() concatenates rd2 after rd1 (rd2 is copied, rd1 is modified) <br/> <b>rd1</b>: the leftside <br/> <b>rd2</b>: the rightside <br/> Returns LDNS_STATUS_OK on success</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
