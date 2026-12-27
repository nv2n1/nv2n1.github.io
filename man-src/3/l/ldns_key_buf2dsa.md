---

title: "ldns_key_buf2dsa(3)"
name: "ldns_key_buf2dsa"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_key_buf2dsa/"
description: "ldns_key_buf2dsa, ldns_key_buf2rsa – convert buffer to openssl key"
---

<p>ldns_key_buf2dsa, ldns_key_buf2rsa – convert buffer to openssl key</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
DSA* ldns_key_buf2dsa(const ldns_buffer *key);
RSA* ldns_key_buf2rsa(const ldns_buffer *key);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_key_buf2dsa</i>() converts a buffer holding key material to a DSA key in openssl.</p>
<p><b>key</b>: the key to convert <br/> Returns a DSA * structure with the key material</p>
<p><i>ldns_key_buf2rsa</i>() converts a buffer holding key material to a RSA key in openssl.</p>
<p><b>key</b>: the key to convert <br/> Returns a RSA * structure with the key material</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key_rr2ds</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
