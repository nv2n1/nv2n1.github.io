---

title: "ldns_update_pkt_tsig_add(3)"
name: "ldns_update_pkt_tsig_add"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_update_pkt_tsig_add/"
description: "ldns_update_pkt_tsig_add – add resolver's tsig credentials to an ldns_pkt"
---

<p>ldns_update_pkt_tsig_add – add resolver's tsig credentials to an ldns_pkt</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_update_pkt_tsig_add(ldns_pkt *p, const ldns_resolver *r);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_update_pkt_tsig_add</i>() add tsig credentials to a packet from a resolver <br/> <b>p</b>: packet to copy to <br/> <b>r</b>: resolver to copy from</p>
<p>Returns status whether successful or not</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_update_pkt_new</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
