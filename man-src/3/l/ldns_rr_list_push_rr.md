---

title: "ldns_rr_list_push_rr(3)"
name: "ldns_rr_list_push_rr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_list_push_rr/"
description: "ldns_rr_list_cat, ldns_rr_list_push_rr, ldns_rr_list_pop_rr – ldns_rr_list manipulation"
---

<p>ldns_rr_list_cat, ldns_rr_list_push_rr, ldns_rr_list_pop_rr – ldns_rr_list manipulation</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
bool ldns_rr_list_cat(ldns_rr_list *left, const ldns_rr_list *right);
bool ldns_rr_list_push_rr(ldns_rr_list *rr_list, const ldns_rr *rr);
ldns_rr* ldns_rr_list_pop_rr(ldns_rr_list *rr_list);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_list_cat</i>() concatenates two ldns_rr_lists together. This modifies *left (to extend it and add the pointers from *right). <br/> <b>left</b>: the leftside <br/> <b>right</b>: the rightside <br/> Returns a left with right concatenated to it</p>
<p><i>ldns_rr_list_push_rr</i>() pushes an rr to an rrlist. <br/> <b>rr_list</b>: the rr_list to push to <br/> <b>rr</b>: the rr to push <br/> Returns false on error, otherwise true</p>
<p><i>ldns_rr_list_pop_rr</i>() pops the last rr from an rrlist. <br/> <b>rr_list</b>: the rr_list to pop from <br/> Returns NULL if nothing to pop. Otherwise the popped RR</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
