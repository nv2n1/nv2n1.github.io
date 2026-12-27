---

title: "ldns_rr_dnskey_set_algorithm(3)"
name: "ldns_rr_dnskey_set_algorithm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_dnskey_set_algorithm/"
description: "ldns_rr_dnskey_flags, ldns_rr_dnskey_set_flags, ldns_rr_dnskey_protocol, ldns_rr_dnskey_set_protocol, ldns_rr_dnskey_algorithm, ldns_rr_dnskey_set_algorithm, ldns_rr_dnskey_key, ldns_rr_dnskey_set_key – get and set DNSKEY RR rdata fields"
---

<p>ldns_rr_dnskey_flags, ldns_rr_dnskey_set_flags, ldns_rr_dnskey_protocol, ldns_rr_dnskey_set_protocol, ldns_rr_dnskey_algorithm, ldns_rr_dnskey_set_algorithm, ldns_rr_dnskey_key, ldns_rr_dnskey_set_key – get and set DNSKEY RR rdata fields</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_rr_dnskey_flags(const ldns_rr *r);
bool ldns_rr_dnskey_set_flags(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_dnskey_protocol(const ldns_rr *r);
bool ldns_rr_dnskey_set_protocol(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_dnskey_algorithm(const ldns_rr *r);
bool ldns_rr_dnskey_set_algorithm(ldns_rr *r, ldns_rdf *f);
ldns_rdf* ldns_rr_dnskey_key(const ldns_rr *r);
bool ldns_rr_dnskey_set_key(ldns_rr *r, ldns_rdf *f);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_dnskey_flags</i>() returns the flags of a LDNS_RR_TYPE_DNSKEY rr <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the flags or NULL on failure</p>
<p><i>ldns_rr_dnskey_set_flags</i>() sets the flags of a LDNS_RR_TYPE_DNSKEY rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the flags to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_dnskey_protocol</i>() returns the protocol of a LDNS_RR_TYPE_DNSKEY rr <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the protocol or NULL on failure</p>
<p><i>ldns_rr_dnskey_set_protocol</i>() sets the protocol of a LDNS_RR_TYPE_DNSKEY rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the protocol to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_dnskey_algorithm</i>() returns the algorithm of a LDNS_RR_TYPE_DNSKEY rr <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the algorithm or NULL on failure</p>
<p><i>ldns_rr_dnskey_set_algorithm</i>() sets the algorithm of a LDNS_RR_TYPE_DNSKEY rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the algorithm to set <br/> Returns true on success, false otherwise</p>
<p><i>ldns_rr_dnskey_key</i>() returns the key data of a LDNS_RR_TYPE_DNSKEY rr <br/> <b>r</b>: the resource record <br/> Returns a ldns_rdf* with the key data or NULL on failure</p>
<p><i>ldns_rr_dnskey_set_key</i>() sets the key data of a LDNS_RR_TYPE_DNSKEY rr <br/> <b>r</b>: the rr to use <br/> <b>f</b>: the key data to set <br/> Returns true on success, false otherwise</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
