---

title: "ldns_pkt_tsig_verify(3)"
name: "ldns_pkt_tsig_verify"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_pkt_tsig_verify/"
description: "ldns_pkt_tsig_verify, ldns_pkt_tsig_sign – tsig signing and verification"
---

<p>ldns_pkt_tsig_verify, ldns_pkt_tsig_sign – tsig signing and verification</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
bool ldns_pkt_tsig_verify(ldns_pkt *pkt, const uint8_t *wire, size_t wire_size, const char *key_name, const char *key_data, const ldns_rdf *mac);
ldns_status ldns_pkt_tsig_sign(ldns_pkt *pkt, const char *key_name, const char *key_data, uint16_t fudge, const char *algorithm_name, const ldns_rdf *query_mac);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_pkt_tsig_verify</i>() verifies the tsig rr for the given packet and key. The wire must be given too because tsig does not sign normalized packets. <br/> <b>pkt</b>: the packet to verify <br/> <b>wire</b>: needed to verify the mac <br/> <b>wire_size</b>: size of wire <br/> <b>key_name</b>: the name of the shared key <br/> <b>key_data</b>: the key in base 64 format <br/> <b>mac</b>: original mac <br/> Returns true if tsig is correct, false if not, or if tsig is not set</p>
<p><i>ldns_pkt_tsig_sign</i>() creates a tsig rr for the given packet and key. <br/> <b>pkt</b>: the packet to sign <br/> <b>key_name</b>: the name of the shared key <br/> <b>key_data</b>: the key in base 64 format <br/> <b>fudge</b>: seconds of error permitted in time signed <br/> <b>algorithm_name</b>: the name of the algorithm used <br/> <b>query_mac</b>: is added to the digest if not NULL (so NULL is for signing queries, not NULL is for signing answers) <br/> Returns status (OK if success)</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
