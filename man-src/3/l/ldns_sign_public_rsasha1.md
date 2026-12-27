---

title: "ldns_sign_public_rsasha1(3)"
name: "ldns_sign_public_rsasha1"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_sign_public_rsasha1/"
description: "ldns_sign_public_dsa, ldns_sign_public_rsamd5, ldns_sign_public_rsasha1 – sign buffer"
---

<p>ldns_sign_public_dsa, ldns_sign_public_rsamd5, ldns_sign_public_rsasha1 – sign buffer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_sign_public_dsa(ldns_buffer *to_sign, DSA *key);
ldns_rdf* ldns_sign_public_rsamd5(ldns_buffer *to_sign, RSA *key);
ldns_rdf* ldns_sign_public_rsasha1(ldns_buffer *to_sign, RSA *key);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_sign_public_dsa</i>() Sign a buffer with the DSA key (hash with SHA1)</p>
<p><b>to_sign</b>: The ldns_buffer containing raw data that is to be signed <br/> <b>key</b>: The DSA key structure to sign with <br/> Returns a ldns_rdf for the RRSIG ldns_rr</p>
<p><i>ldns_sign_public_rsamd5</i>() Sign a buffer with the RSA key (hash with MD5) <br/> <b>to_sign</b>: buffer with the data <br/> <b>key</b>: the key to use <br/> Returns a ldns_rdf with the signed data</p>
<p><i>ldns_sign_public_rsasha1</i>() Sign a buffer with the RSA key (hash with SHA1) <br/> <b>to_sign</b>: buffer with the data <br/> <b>key</b>: the key to use <br/> Returns a ldns_rdf with the signed data</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_sign_public</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
