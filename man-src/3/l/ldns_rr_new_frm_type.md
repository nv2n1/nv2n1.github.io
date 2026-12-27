---

title: "ldns_rr_new_frm_type(3)"
name: "ldns_rr_new_frm_type"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_new_frm_type/"
description: "ldns_rr_new, ldns_rr_new_frm_type, ldns_rr_new_frm_str, ldns_rr_new_frm_fp, ldns_rr_free, ldns_rr_print – ldns_rr creation, destruction and printing"
---

<p>ldns_rr_new, ldns_rr_new_frm_type, ldns_rr_new_frm_str, ldns_rr_new_frm_fp, ldns_rr_free, ldns_rr_print – ldns_rr creation, destruction and printing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr* ldns_rr_new(void);
ldns_rr* ldns_rr_new_frm_type(ldns_rr_type t);
ldns_status ldns_rr_new_frm_str(ldns_rr **n, const char *str, uint32_t default_ttl, const ldns_rdf *origin, ldns_rdf **prev);
ldns_status ldns_rr_new_frm_fp(ldns_rr **rr, FILE *fp, uint32_t *default_ttl, ldns_rdf **origin, ldns_rdf **prev);
void ldns_rr_free(ldns_rr *rr);
void ldns_rr_print(FILE *output, const ldns_rr *rr);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr_new</i>() creates a new rr structure. <br/> Returns ldns_rr *</p>
<p><i>ldns_rr_new_frm_type</i>() creates a new rr structure, based on the given type. alloc enough space to hold all the rdf's</p>
<p><i>ldns_rr_new_frm_str</i>() creates an rr from a string. The string should be a fully filled-in rr, like ownername &amp;lt;space&amp;gt; TTL &amp;lt;space&amp;gt; CLASS &amp;lt;space&amp;gt; TYPE &amp;lt;space&amp;gt; RDATA. <br/> <b>n</b>: the rr to return <br/> <b>str</b>: the string to convert <br/> <b>default_ttl</b>: default ttl value for the rr. If 0 DEF_TTL will be used <br/> <b>origin</b>: when the owner is relative add this. The caller must ldns_rdf_deep_free it. <br/> <b>prev</b>: the previous ownername. if this value is not NULL, the function overwrites this with the ownername found in this string. The caller must then ldns_rdf_deep_free it. <br/> Returns a status msg describing an error or LDNS_STATUS_OK</p>
<p><i>ldns_rr_new_frm_fp</i>() creates a new rr from a file containing a string. <br/> <b>rr</b>: the new rr <br/> <b>fp</b>: the file pointer to use <br/> <b>default_ttl</b>: pointer to a default ttl for the rr. If NULL DEF_TTL will be used the pointer will be updated if the file contains a $TTL directive <br/> <b>origin</b>: when the owner is relative add this the pointer will be updated if the file contains a $ORIGIN directive The caller must ldns_rdf_deep_free it. <br/> <b>prev</b>: when the owner is whitespaces use this as the * ownername the pointer will be updated after the call The caller must ldns_rdf_deep_free it. <br/> Returns a ldns_status with an error or LDNS_STATUS_OK</p>
<p><i>ldns_rr_free</i>() frees an RR structure <br/> <b>*rr</b>: the RR to be freed <br/> Returns void</p>
<p><i>ldns_rr_print</i>() Prints the data in the resource record to the given file stream (in presentation format)</p>
<p><b>output</b>: the file stream to print to <br/> <b>rr</b>: the resource record to print <br/> Returns void</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr</i>, <i>ldns_rr_list</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
