---

title: "ldns_dname_str_absolute(3)"
name: "ldns_dname_str_absolute"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dname_str_absolute/"
description: "ldns_dname_is_subdomain, ldns_dname_str_absolute, ldns_dname_label – check properties of dnames"
---

<p>ldns_dname_is_subdomain, ldns_dname_str_absolute, ldns_dname_label – check properties of dnames</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
bool ldns_dname_is_subdomain(const ldns_rdf *sub, const ldns_rdf *parent);
bool ldns_dname_str_absolute(const char *dname_str);
ldns_rdf * ldns_dname_label(const ldns_rdf *rdf, uint8_t labelpos);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dname_is_subdomain</i>() test whether the name sub falls under parent (i.e. is a subdomain of parent). This function will return false if the given dnames are equal. <br/> <b>sub</b>: the name to test <br/> <b>parent</b>: the parent's name <br/> Returns true if sub falls under parent, otherwise false</p>
<p><i>ldns_dname_str_absolute</i>() Checks whether the given dname string is absolute (i.e. ends with a '.') <br/> <b>*dname_str</b>: a string representing the dname <br/> Returns true or false</p>
<p><i>ldns_dname_label</i>() look inside the rdf and if it is an LDNS_RDF_TYPE_DNAME try and retrieve a specific label. The labels are numbered starting from 0 (left most). <br/> <b>rdf</b>: the rdf to look in <br/> <b>labelpos</b>: return the label with this number <br/> Returns a ldns_rdf* with the label as name or NULL on error</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
