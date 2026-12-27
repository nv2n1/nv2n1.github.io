---

title: "ldns_get_rr_list_addr_by_name(3)"
name: "ldns_get_rr_list_addr_by_name"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_get_rr_list_addr_by_name/"
description: "ldns_get_rr_list_addr_by_name, ldns_get_rr_list_name_by_addr – get addresses by name or names by address"
---

<p>ldns_get_rr_list_addr_by_name, ldns_get_rr_list_name_by_addr – get addresses by name or names by address</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr_list* ldns_get_rr_list_addr_by_name(ldns_resolver *r, const ldns_rdf *name, ldns_rr_class c, uint16_t flags);
ldns_rr_list* ldns_get_rr_list_name_by_addr(ldns_resolver *r, const ldns_rdf *addr, ldns_rr_class c, uint16_t flags);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_get_rr_list_addr_by_name</i>() Ask the resolver about name and return all address records <br/> <b>r</b>: the resolver to use <br/> <b>name</b>: the name to look for <br/> <b>c</b>: the class to use <br/> <b>flags</b>: give some optional flags to the query</p>
<p><i>ldns_get_rr_list_name_by_addr</i>() ask the resolver about the address and return the name <br/> <b>r</b>: the resolver to use <br/> <b>addr</b>: the addr to look for <br/> <b>c</b>: the class to use <br/> <b>flags</b>: give some optional flags to the query</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr_list</i>, <i>ldns_rr</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
