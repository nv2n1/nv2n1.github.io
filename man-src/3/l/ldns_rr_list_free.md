---

title: "ldns_rr_list_free(3)"
name: "ldns_rr_list_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_list_free/"
description: "ldns_rr_list_new, ldns_rr_list_free – ldns_rr_list creation and destruction"
---

<p>ldns_rr_list_new, ldns_rr_list_free – ldns_rr_list creation and destruction</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr_list* ldns_rr_list_new(void);
void ldns_rr_list_free(ldns_rr_list *rr_list);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_list_new</i>() creates a new rr_list structure. <br/> Returns a new rr_list structure</p>
<p><i>ldns_rr_list_free</i>() frees an rr_list structure. <br/> <b>rr_list</b>: the list to free</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
