---

title: "ldns_rdf_get_type(3)"
name: "ldns_rdf_get_type"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rdf_get_type/"
description: "ldns_rdf_size, ldns_rdf_get_type, ldns_rdf_data, ldns_rdf_compare – get rdf attributes"
---

<p>ldns_rdf_size, ldns_rdf_get_type, ldns_rdf_data, ldns_rdf_compare – get rdf attributes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
size_t ldns_rdf_size(const ldns_rdf *rd);
ldns_rdf_type ldns_rdf_get_type(const ldns_rdf *rd);
uint8_t* ldns_rdf_data(const ldns_rdf *rd);
int ldns_rdf_compare(const ldns_rdf *rd1, const ldns_rdf *rd2);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rdf_size</i>() returns the size of the rdf. <br/> <b>*rd</b>: the rdf to read from <br/> Returns uint16_t with the size</p>
<p><i>ldns_rdf_get_type</i>() returns the type of the rdf. We need to insert _get_ here to prevent conflict the rdf_type TYPE. <br/> <b>*rd</b>: the rdf to read from <br/> Returns ldns_rdf_type with the type</p>
<p><i>ldns_rdf_data</i>() returns the data of the rdf. <br/> <b>*rd</b>: the rdf to read from</p>
<p>Returns uint8_t* pointer to the rdf's data</p>
<p><i>ldns_rdf_compare</i>() compares two rdf's on their wire formats. (To order dnames according to rfc4034, use ldns_dname_compare) <br/> <b>rd1</b>: the first one <br/> <b>rd2</b>: the second one <br/> Returns 0 if equal <br/> Returns -1 if rd1 comes before rd2 <br/> Returns +1 if rd2 comes before rd1</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rdf</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
