---

title: "ldns_rdf_new_frm_data(3)"
name: "ldns_rdf_new_frm_data"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rdf_new_frm_data/"
description: "ldns_rdf_new, ldns_rdf_clone, ldns_rdf_new_frm_data, ldns_rdf_new_frm_str, ldns_rdf_new_frm_fp, ldns_rdf_free, ldns_rdf_deep_free, ldns_rdf_print – ldns_rdf creation, destruction and printing"
---

<p>ldns_rdf_new, ldns_rdf_clone, ldns_rdf_new_frm_data, ldns_rdf_new_frm_str, ldns_rdf_new_frm_fp, ldns_rdf_free, ldns_rdf_deep_free, ldns_rdf_print – ldns_rdf creation, destruction and printing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rdf* ldns_rdf_new(ldns_rdf_type type, size_t size, void *data);
ldns_rdf* ldns_rdf_clone(const ldns_rdf *rd);
ldns_rdf* ldns_rdf_new_frm_data(ldns_rdf_type type, size_t size, const void *data);
ldns_rdf* ldns_rdf_new_frm_str(ldns_rdf_type type, const char *str);
ldns_status ldns_rdf_new_frm_fp(ldns_rdf **r, ldns_rdf_type type, FILE *fp);
void ldns_rdf_free(ldns_rdf *rd);
void ldns_rdf_deep_free(ldns_rdf *rd);
void ldns_rdf_print(FILE *output, const ldns_rdf *rdf);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rdf_new</i>() allocates a new rdf structure and fills it. This function DOES NOT copy the contents from the buffer, unlike ldns_rdf_new_frm_data() <br/> <b>type</b>: type of the rdf <br/> <b>size</b>: size of the buffer <br/> <b>data</b>: pointer to the buffer to be copied <br/> Returns the new rdf structure or NULL on failure</p>
<p><i>ldns_rdf_clone</i>() clones a rdf structure. The data is copied. <br/> <b>rd</b>: rdf to be copied <br/> Returns a new rdf structure</p>
<p><i>ldns_rdf_new_frm_data</i>() allocates a new rdf structure and fills it. This function _does_ copy the contents from the buffer, unlike ldns_rdf_new() <br/> <b>type</b>: type of the rdf <br/> <b>size</b>: size of the buffer <br/> <b>data</b>: pointer to the buffer to be copied <br/> Returns the new rdf structure or NULL on failure</p>
<p><i>ldns_rdf_new_frm_str</i>() creates a new rdf from a string. <br/> <b>type</b>: type to use <br/> <b>str</b>: string to use <br/> Returns ldns_rdf* or NULL in case of an error</p>
<p><i>ldns_rdf_new_frm_fp</i>() creates a new rdf from a file containing a string. <br/> <b>r</b>: the new rdf <br/> <b>type</b>: type to use <br/> <b>fp</b>: the file pointer to use <br/> Returns LDNS_STATUS_OK or the error</p>
<p><i>ldns_rdf_free</i>() frees a rdf structure, leaving the data pointer intact. <br/> <b>rd</b>: the pointer to be freed <br/> Returns void</p>
<p><i>ldns_rdf_deep_free</i>() frees a rdf structure _and_ frees the data. rdf should be created with _new_frm_data <br/> <b>rd</b>: the rdf structure to be freed <br/> Returns void</p>
<p><i>ldns_rdf_print</i>() Prints the data in the rdata field to the given file stream (in presentation format)</p>
<p><b>output</b>: the file stream to print to <br/> <b>rdf</b>: the rdata field to print <br/> Returns void</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rdf</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
