---

title: "ldns_rdf_set_size(3)"
name: "ldns_rdf_set_size"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rdf_set_size/"
description: "ldns_rdf_set_size, ldns_rdf_set_type, ldns_rdf_set_data – set rdf attributes"
---

<p>ldns_rdf_set_size, ldns_rdf_set_type, ldns_rdf_set_data – set rdf attributes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_rdf_set_size(ldns_rdf *rd, size_t size);
void ldns_rdf_set_type(ldns_rdf *rd, ldns_rdf_type type);
void ldns_rdf_set_data(ldns_rdf *rd, void *data);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rdf_set_size</i>() sets the size of the rdf. <br/> <b>*rd</b>: the rdf to operate on <br/> <b>size</b>: the new size <br/> Returns void</p>
<p><i>ldns_rdf_set_type</i>() sets the size of the rdf. <br/> <b>*rd</b>: the rdf to operate on <br/> <b>type</b>: the new type <br/> Returns void</p>
<p><i>ldns_rdf_set_data</i>() sets the size of the rdf. <br/> <b>*rd</b>: the rdf to operate on <br/> <b>*data</b>: pointer to the new data <br/> Returns void</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rdf</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
