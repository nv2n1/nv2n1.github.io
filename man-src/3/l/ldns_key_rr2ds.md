---

title: "ldns_key_rr2ds(3)"
name: "ldns_key_rr2ds"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_key_rr2ds/"
description: "ldns_key_rr2ds – create DS rr from DNSKEY rr"
---

<p>ldns_key_rr2ds – create DS rr from DNSKEY rr</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr* ldns_key_rr2ds(const ldns_rr *key, ldns_hash h);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_key_rr2ds</i>() returns a new DS rr that represents the given key rr.</p>
<p><b>*key</b>: the key to convert <br/> <b>h</b>: the hash to use LDNS_SHA1/LDNS_SHA256</p>
<p>Returns ldns_rr* a new rr pointer to a DS</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
