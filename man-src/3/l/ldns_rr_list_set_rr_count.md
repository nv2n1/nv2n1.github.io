---

title: "ldns_rr_list_set_rr_count(3)"
name: "ldns_rr_list_set_rr_count"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_list_set_rr_count/"
description: "ldns_rr_list_rr_count, ldns_rr_list_set_rr_count – get and set ldns_rr_list length"
---

<p>ldns_rr_list_rr_count, ldns_rr_list_set_rr_count – get and set ldns_rr_list length</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
size_t ldns_rr_list_rr_count(const ldns_rr_list *rr_list);
void ldns_rr_list_set_rr_count(ldns_rr_list *rr_list, size_t count);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_list_rr_count</i>() returns the number of rr's in an rr_list. <br/> <b>rr_list</b>: the rr_list to read from <br/> Returns the number of rr's</p>
<p><i>ldns_rr_list_set_rr_count</i>() sets the number of rr's in an rr_list. <br/> <b>rr_list</b>: the rr_list to set the count on <br/> <b>count</b>: the number of rr in this list <br/> Returns void</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
