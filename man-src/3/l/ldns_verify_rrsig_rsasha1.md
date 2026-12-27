---

title: "ldns_verify_rrsig_rsasha1(3)"
name: "ldns_verify_rrsig_rsasha1"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_verify_rrsig_rsasha1/"
description: "ldns_verify_rrsig_dsa, ldns_verify_rrsig_rsasha1, ldns_verify_rrsig_rsamd5 – verify signature data buffers"
---

<p>ldns_verify_rrsig_dsa, ldns_verify_rrsig_rsasha1, ldns_verify_rrsig_rsamd5 – verify signature data buffers</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_verify_rrsig_dsa(ldns_buffer *sig, ldns_buffer *rrset, ldns_buffer *key);
ldns_status ldns_verify_rrsig_rsasha1(ldns_buffer *sig, ldns_buffer *rrset, ldns_buffer *key);
ldns_status ldns_verify_rrsig_rsamd5(ldns_buffer *sig, ldns_buffer *rrset, ldns_buffer *key);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_verify_rrsig_dsa</i>() verifies a buffer with signature data (DSA) for a buffer with rrset data with a buffer with key data.</p>
<p><b>sig</b>: the signature data <br/> <b>rrset</b>: the rrset data, sorted and processed for verification <br/> <b>key</b>: the key data</p>
<p><i>ldns_verify_rrsig_rsasha1</i>() verifies a buffer with signature data (RSASHA1) for a buffer with rrset data with a buffer with key data.</p>
<p><b>sig</b>: the signature data <br/> <b>rrset</b>: the rrset data, sorted and processed for verification <br/> <b>key</b>: the key data</p>
<p><i>ldns_verify_rrsig_rsamd5</i>() verifies a buffer with signature data (RSAMD5) for a buffer with rrset data with a buffer with key data.</p>
<p><b>sig</b>: the signature data <br/> <b>rrset</b>: the rrset data, sorted and processed for verification <br/> <b>key</b>: the key data</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>, <i>ldns_sign_public</i>, <i>ldns_zone_sign</i>, <i>ldns_verify</i>, <i>ldns_verify_rrsig</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
