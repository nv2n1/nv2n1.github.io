---

title: "ldns_sign_public(3)"
name: "ldns_sign_public"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_sign_public/"
description: "ldns_sign_public – sign an rrset"
---

<p>ldns_sign_public – sign an rrset</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr_list* ldns_sign_public(ldns_rr_list *rrset, ldns_key_list *keys);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_sign_public</i>() Sign an rrset <br/> <b>rrset</b>: the rrset <br/> <b>keys</b>: the keys to use <br/> Returns a rr_list with the signatures</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_sign_public_dsa</i>, <i>ldns_sign_public_rsamd5</i>, <i>ldns_sign_public_rsasha1</i>, <i>ldns_verify</i>, <i>ldns_verify_rrsig</i>, <i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
