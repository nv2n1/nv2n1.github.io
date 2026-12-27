---

title: "ldns_key_list_push_key(3)"
name: "ldns_key_list_push_key"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_key_list_push_key/"
description: "ldns_key_list_push_key, ldns_key_list_pop_key – manipulate ldns_key_list"
---

<p>ldns_key_list_push_key, ldns_key_list_pop_key – manipulate ldns_key_list</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
bool ldns_key_list_push_key(ldns_key_list *key_list, ldns_key *key);
ldns_key* ldns_key_list_pop_key(ldns_key_list *key_list);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_key_list_push_key</i>() pushes a key to a keylist <br/> <b>key_list</b>: the key_list to push to <br/> <b>key</b>: the key to push <br/> Returns false on error, otherwise true</p>
<p><i>ldns_key_list_pop_key</i>() pops the last rr from a keylist <br/> <b>key_list</b>: the rr_list to pop from <br/> Returns NULL if nothing to pop. Otherwise the popped RR</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
