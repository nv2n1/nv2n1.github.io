---

title: "ldns_getaddrinfo(3)"
name: "ldns_getaddrinfo"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_getaddrinfo/"
description: "ldns_getaddrinfo – mimic libc getaddrinfo"
---

<p>ldns_getaddrinfo – mimic libc getaddrinfo</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
uint16_t ldns_getaddrinfo(ldns_resolver *res, const ldns_rdf *node, ldns_rr_class c, ldns_rr_list **list);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_getaddrinfo</i>() This function is a wrapper function for ldns_get_rr_list_name_by_addr and ldns_get_rr_list_addr_by_name. It's name is from the getaddrinfo() library call. It tries to mimic that call, but without the lowlevel stuff. <br/> <b>res</b>: The resolver. If this value is NULL then a resolver will be created by ldns_getaddrinfo. <br/> <b>node</b>: the name or ip address to look up <br/> <b>c</b>: the class to look in <br/> <b>list</b>: put the found RR's in this list <br/> Returns the number of RR found.</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
