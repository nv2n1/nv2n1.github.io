---

title: "ldns_dname_new_frm_data(3)"
name: "ldns_dname_new_frm_data"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dname_new_frm_data/"
description: "ldns_dname_new, ldns_dname_new_frm_str, ldns_dname_new_frm_data – create a dname"
---

<p>ldns_dname_new, ldns_dname_new_frm_str, ldns_dname_new_frm_data – create a dname</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_dname_new(uint16_t s, void *data);
ldns_rdf* ldns_dname_new_frm_str(const char *str);
ldns_rdf* ldns_dname_new_frm_data(uint16_t size, const void *data);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dname_new</i>() Create a new dname rdf from a string. The data pointer is stored in the rdf, not a copy of the data <br/> <b>s</b>: the size of the new dname <br/> <b>*data</b>: pointer to the actual data</p>
<p>Returns ldns_rdf*</p>
<p><i>ldns_dname_new_frm_str</i>() creates a new dname rdf from a string. <br/> <b>str</b>: string to use <br/> Returns ldns_rdf* or NULL in case of an error</p>
<p><i>ldns_dname_new_frm_data</i>() Create a new dname rdf from data (the data is copied) <br/> <b>size</b>: the size of the data <br/> <b>*data</b>: pointer to the actual data</p>
<p>Returns ldns_rdf*</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_pkt_query_new_frm_str</i>, <i>ldns_rdf_new_frm_str</i>, <i>ldns_rr_new_frm_str</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
