---

title: "ldns_rr_descriptor_field_type(3)"
name: "ldns_rr_descriptor_field_type"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_descriptor_field_type/"
description: "ldns_rr_descriptor, ldns_rr_descript, ldns_rr_descriptor_minimum, ldns_rr_descriptor_maximum, ldns_rr_descriptor_field_type – rdata field descriptors"
---

<p>ldns_rr_descriptor, ldns_rr_descript, ldns_rr_descriptor_minimum, ldns_rr_descriptor_maximum, ldns_rr_descriptor_field_type – rdata field descriptors</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
const ldns_rr_descriptor* ldns_rr_descript(uint16_t type);
size_t ldns_rr_descriptor_minimum(const ldns_rr_descriptor *descriptor);
size_t ldns_rr_descriptor_maximum(const ldns_rr_descriptor *descriptor);
ldns_rdf_type ldns_rr_descriptor_field_type(const ldns_rr_descriptor *descriptor, size_t field);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_descriptor</i> <br/> Contains all information about resource record types.</p>
<p>This structure contains, for all rr types, the rdata fields that are defined. <br/> struct ldns_struct_rr_descriptor <br/> { <br/> <b>Type of the RR that is described here:</b> <br/> ldns_rr_type _type; <br/> <b>Textual name of the RR type.:</b> <br/> const char *_name; <br/> <b>Minimum number of rdata fields in the RRs of this type.:</b> <br/> uint8_t _minimum; <br/> <b>Maximum number of rdata fields in the RRs of this type.:</b> <br/> uint8_t _maximum; <br/> <b>Wireformat specification for the rr, i.e. the types of rdata fields in their respective order.:</b> <br/> const ldns_rdf_type *_wireformat; <br/> <b>Special rdf types:</b> <br/> ldns_rdf_type _variable; <br/> <b>Specifies whether compression can be used for dnames in this RR type.:</b> <br/> ldns_rr_compress _compress; <br/> <b>The number of DNAMEs in the _wireformat string, for parsing.:</b> <br/> uint8_t _dname_count; <br/> }; <br/> typedef struct ldns_struct_rr_descriptor ldns_rr_descriptor;</p>
<p><i>ldns_rr_descript</i>() returns the resource record descriptor for the given rr type.</p>
<p><b>type</b>: the type value of the rr type <br/> Returns the ldns_rr_descriptor for this type</p>
<p><i>ldns_rr_descriptor_minimum</i>() returns the minimum number of rdata fields of the rr type this descriptor describes.</p>
<p><b>descriptor</b>: for an rr type <br/> Returns the minimum number of rdata fields</p>
<p><i>ldns_rr_descriptor_maximum</i>() returns the maximum number of rdata fields of the rr type this descriptor describes.</p>
<p><b>descriptor</b>: for an rr type <br/> Returns the maximum number of rdata fields</p>
<p><i>ldns_rr_descriptor_field_type</i>() returns the rdf type for the given rdata field number of the rr type for the given descriptor.</p>
<p><b>descriptor</b>: for an rr type <br/> <b>field</b>: the field number <br/> Returns the rdf type for the field</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rdf</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
