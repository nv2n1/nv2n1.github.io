---
title: "snmp_set_var_typed_integer(3)"
name: "snmp_set_var_typed_integer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp_set_var_typed_integer/"
description: "snmp_set_var_typed_integer – netsnmp_varbind_api functions"
---

<p>snmp_pdu_add_variable, snmp_varlist_add_variable, snmp_add_null_var, snmp_clone_varbind, snmp_set_var_objid, snmp_set_var_value, snmp_set_var_typed_value, snmp_set_var_typed_integer, print_variable, fprint_variable, snprint_variable, print_value, fprint_value, snprint_value, snmp_free_var, snmp_free_varbind - netsnmp_varbind_api functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;net-snmp/varbind_api.h&gt;</code></pre><h3>Creation</h3><pre><code>netsnmp_variable_list *snmp_pdu_add_variable(
netsnmp_pdu *pdu,
const oid *objid, size_t objidlen,
u_char type, const void *value, size_t len);
netsnmp_variable_list *snmp_varlist_add_variable(
netsnmp_variable_list *varlist,
const oid *objid, size_t objidlen,
u_char type, const void *value, size_t len);
netsnmp_variable_list *snmp_add_null_var(
netsnmp_pdu *pdu,
const oid *objid, size_t objidlen);
netsnmp_variable_list *snmp_clone_varbind(
netsnmp_variable_list *varlist);</code></pre><h3>Setting Values</h3><pre><code>int snmp_set_var_objid( netsnmp_variable_list* variable,
const oid * objid, size_t objidlen);
int snmp_set_var_value( netsnmp_variable_list* variable,
const void * value, size_t vallen);
int snmp_set_var_typed_value( netsnmp_variable_list* variable,
u_char type,
const void * value, size_t vallen);
int snmp_set_var_typed_integer( netsnmp_variable_list* variable,
u_char type, long value);</code></pre><h3>Output</h3><pre><code>void print_variable(const oid *objid, size_t objidlen,
const netsnmp_variable_list *variable);
void fprint_variable(FILE *fp,
const oid *objid, size_t objidlen,
const netsnmp_variable_list *variable);
int snprint_variable(char *buf, size_t len,
const oid *objid, size_t objidlen,
const netsnmp_variable_list *variable);
void print_value(const oid *objid, size_t objidlen,
const netsnmp_variable_list *variable);
void fprint_value(FILE *fp,
const oid *objid, size_t objidlen,
const netsnmp_variable_list *variable);
int snprint_value(char *buf, size_t len,
const oid *objid, size_t objidlen,
const netsnmp_variable_list *variable);</code></pre><h3>Deletion</h3><pre><code>void snmp_free_var( netsnmp_variable_list *variable);
void snmp_free_varbind( netsnmp_variable_list *variables);</code></pre><h2>DESCRIPTION</h2>
<p>The functions dealing with variable bindings fall into four groups - dealing with the creation, setting of values, output and deletion of varbinds.</p> <h3>Creation</h3>
<p><b>snmp_pdu_add_variable</b> will create a new varbind structure, initialised with the name ( <i>objid</i>, <i>objidlen</i> ), syntax ( <i>type</i> ) and value ( <i>value , len</i> ) provided. This varbind is then added to the end of the varbind list in the given PDU.</p>
<p><b>snmp_varlist_add_variable</b> is similar, but appends the new varbind to the end of the varbind list provided. When adding the first varbind to an empty list, simply pass the address of the head of the list:</p>
<dl> 
 
<dd>netsnmp_variable_list *vl = NULL; <br/> snmp_varlist_add_variable( <br/> &amp;vl, name1, name1_len, <br/> ASN_<i>TYPE</i>, &amp;val1, val1_len); <br/> snmp_varlist_add_variable( <br/> &amp;vl, name2, name2_len, <br/> ASN_<i>TYPE</i>, &amp;val2, val2_len);</dd>
</dl>
<p>In both cases, the routine will return a pointer to the new varbind structure (or NULL if the varbind creation fails).</p>
<p><b>snmp_add_null_var</b> is a convenience function to add an empty varbind to the PDU. without needing to specify the NULL value explicitly. This is the normal mechanism for constructing a GET (or similar) information retrieval request. <br/> Again, this returns a pointer to the new varbind, or NULL.</p>
<p><b>snmp_clone_varbind</b> creates a copy of each varbind in the specified list, returning a pointer to the head of the new list (or NULL if the cloning fails). <br/>
</p> <h3>Setting of values</h3>
<p><b>snmp_set_var_objid</b> sets the name of the varbind structure to the specified OID. <br/> <b>snmp_set_var_typed_value</b> sets the syntax type and value of the varbind structure. <br/> <b>snmp_set_var_value</b> sets the value of the varbind structure, leaving the syntax type unchanged. <br/> <b>snmp_set_var_typed_integer</b> is a convenience function to set the syntax type and value for a 32-bit integer-based varbind.</p>
<p>All four of these return 0 if the assignment is successful, or 1 if it is not.</p> <h3>Output</h3>
<p><b>print_variable</b> will take an object identifier (as returned by <b>read_objid</b>, <b>snmp_parse_oid</b> or <b>get_module_node</b>) and an instance of such a variable, and prints to the standard output the textual form of the object identifier together with the value of the variable.</p>
<p><b>fprint_variable</b> does the same, but prints to the FILE pointer specified by the initial parameter.</p>
<p><b>snprint_variable</b> prints the same information into the buffer pointed to by <i>buf</i> which is of length <i>len</i>. It returns the number of characters printed, or -1 if the buffer was not large enough. In the latter case, <i>buf</i> will typically contained a truncated version of the information (but this behaviour is not guaranteed). This function replaces the obsolete function <b>sprint_variable</b>.</p>
<p><b>print_value</b>, <b>fprint_value</b>, and <b>snprint_value</b> do the same as the equivalent <b>print_variable</b> routines, but only displaying the value of the variable, without the corresponding object identifier.</p>
<p>For displaying the OID of a varbind, see <b><a href="/docs/linux/man/3-netsnmp_mib_api/">netsnmp_mib_api</a></b>(3). <br/>
</p> <h3>Deletion</h3>
<p><b>snmp_free_var</b> releases all memory used by the given varbind structure. <br/> <b>snmp_free_varbind</b> releases all memory used by each varbind structure in the varbind list provided.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-netsnmp_pdu_api/">netsnmp_pdu_api</a></b>(3) <b><a href="/docs/linux/man/3-netsnmp_mib_api/">netsnmp_mib_api</a></b>(3)</p>
