---

title: "ldns_get_rr_class_by_name(3)"
name: "ldns_get_rr_class_by_name"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_get_rr_class_by_name/"
description: "ldns_get_rr_class_by_name, ldns_get_rr_type_by_name – lookup class or type by name"
---

<p>ldns_get_rr_class_by_name, ldns_get_rr_type_by_name – lookup class or type by name</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr_class ldns_get_rr_class_by_name(const char *name);
ldns_rr_type ldns_get_rr_type_by_name(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_get_rr_class_by_name</i>() retrieves a class by looking up its name. <br/> <b>name</b>: string with the name <br/> Returns the cass which corresponds with the name</p>
<p><i>ldns_get_rr_type_by_name</i>() retrieves a rrtype by looking up its name. <br/> <b>name</b>: a string with the name <br/> Returns the type which corresponds with the name</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
