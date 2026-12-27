---
title: "ldns_algorithm(3)"
name: "ldns_algorithm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_algorithm/"
description: "ldns_algorithm – numbers assigned to algorithms used in dns"
---

<p>ldns_algorithm – numbers assigned to algorithms used in dns</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_algorithm</i> <br/> Algorithms used in dns <br/> enum ldns_enum_algorithm <br/> { <br/> LDNS_RSAMD5 = 1, /* RFC 4034,4035 */ <br/> LDNS_DH = 2, <br/> LDNS_DSA = 3, <br/> LDNS_ECC = 4, <br/> LDNS_RSASHA1 = 5, <br/> LDNS_DSA_NSEC3 = 6, <br/> LDNS_RSASHA1_NSEC3 = 7, <br/> LDNS_RSASHA256 = 8, /* RFC 5702 */ <br/> LDNS_RSASHA512 = 10, /* RFC 5702 */ <br/> LDNS_ECC_GOST = 12, /* RFC 5933 */ <br/> LDNS_ECDSAP256SHA256 = 13, /* RFC 6605 */ <br/> LDNS_ECDSAP384SHA384 = 14, /* RFC 6605 */ <br/> LDNS_ED25519		= 15, /* RFC 8080 */ <br/> LDNS_ED448		= 16, /* RFC 8080 */ <br/> LDNS_INDIRECT = 252, <br/> LDNS_PRIVATEDNS = 253, <br/> LDNS_PRIVATEOID = 254 <br/> }; <br/> typedef enum ldns_enum_algorithm ldns_algorithm;</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
