---

title: "ldns_rdf_address_reverse(3)"
name: "ldns_rdf_address_reverse"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rdf_address_reverse/"
description: "ldns_rdf_address_reverse – reverse an address rdf"
---

<p>ldns_rdf_address_reverse – reverse an address rdf</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_rdf_address_reverse(const ldns_rdf *rd);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rdf_address_reverse</i>() reverses an rdf, only actually useful for AAAA and A records. The returned rdf has the type LDNS_RDF_TYPE_DNAME! <br/> <b>*rd</b>: rdf to be reversed <br/> Returns the reversed rdf (a newly created rdf)</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rdf</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
