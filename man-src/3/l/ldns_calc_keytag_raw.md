---
title: "ldns_calc_keytag_raw(3)"
name: "ldns_calc_keytag_raw"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_calc_keytag_raw/"
description: "ldns_calc_keytag, ldns_calc_keytag_raw – calculate ldns keytag"
---

<p>ldns_calc_keytag, ldns_calc_keytag_raw – calculate ldns keytag</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
uint16_t ldns_calc_keytag(const ldns_rr *key);
uint16_t ldns_calc_keytag_raw(const uint8_t* key, size_t keysize);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_calc_keytag</i>() calculates a keytag of a key for use in DNSSEC.</p>
<p><b>key</b>: the key as an RR to use for the calc. <br/> Returns the keytag</p>
<p><i>ldns_calc_keytag_raw</i>() Calculates keytag of DNSSEC key, operates on wireformat rdata. <br/> <b>key</b>: the key as uncompressed wireformat rdata. <br/> <b>keysize</b>: length of key data. <br/> Returns the keytag</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
