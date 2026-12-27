---

title: "ldns_key_list_free(3)"
name: "ldns_key_list_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_key_list_free/"
description: "ldns_key_free, ldns_key_deep_free, ldns_key_list_free – free a ldns_key"
---

<p>ldns_key_free, ldns_key_deep_free, ldns_key_list_free – free a ldns_key</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_key_free(ldns_key *key);
void ldns_key_deep_free(ldns_key *key);
void ldns_key_list_free(ldns_key_list *key_list);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_key_free</i>() frees a key structure, but not its internal data structures</p>
<p><b>key</b>: the key object to free</p>
<p><i>ldns_key_deep_free</i>() frees a key structure and all its internal data structures, except the data set by ldns_key_set_external_key()</p>
<p><b>key</b>: the key object to free</p>
<p><i>ldns_key_list_free</i>() Frees a key list structure <br/> <b>key_list</b>: the key list object to free</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
