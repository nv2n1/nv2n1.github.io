---

title: "ldns_key2rr(3)"
name: "ldns_key2rr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_key2rr/"
description: "ldns_key2rr – convert ldns_key to rr"
---

<p>ldns_key2rr – convert ldns_key to rr</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr* ldns_key2rr(const ldns_key *k);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_key2rr</i>() converts a ldns_key to a public key rr If the key data exists at an external point, the corresponding rdata field must still be added with ldns_rr_rdf_push() to the result rr of this function</p>
<p><b>k</b>: the ldns_key to convert <br/> Returns ldns_rr representation of the key</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
