---

title: "ldns_pkt_verify(3)"
name: "ldns_pkt_verify"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_pkt_verify/"
description: "ldns_pkt_verify – verify a packet"
---

<p>ldns_pkt_verify – verify a packet</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_pkt_verify(const ldns_pkt *p, ldns_rr_type t, const ldns_rdf *o, const ldns_rr_list *k, const ldns_rr_list *s, ldns_rr_list *good_keys);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_pkt_verify</i>() verify a packet <br/> <b>p</b>: the packet <br/> <b>t</b>: the rr set type to check <br/> <b>o</b>: the rr set name to check <br/> <b>k</b>: list of keys <br/> <b>s</b>: list of sigs (may be null) <br/> <b>good_keys</b>: keys which validated the packet <br/> Returns status</p>
 <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_verify</i>, <i>ldns_sign_public</i>, <i>ldns_zone_sign</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
