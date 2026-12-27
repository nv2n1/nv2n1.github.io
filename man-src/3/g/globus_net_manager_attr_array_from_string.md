---

title: "globus_net_manager_attr_array_from_string(3)"
name: "globus_net_manager_attr_array_from_string"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_net_manager_attr_array_from_string/"
description: "globus_net_manager_attr – Attributes"
---

<p>globus_net_manager_attr – Attributes</p>
<p> <br/> - Net Manager Attribute Management Functions.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_net_manager_attr_s Net Manager Attributes.</p><h3>Macros</h3><pre><code>#define GLOBUS_NET_MANAGER_NULL_ATTR
End of attribute array static initializer.</code></pre><h3>Typedefs</h3><pre><code>typedef struct globus_net_manager_attr_s globus_net_manager_attr_t
Net Manager Attributes.</code></pre><h3>Functions</h3><p>globus_result_t globus_net_manager_attr_array_copy (globus_net_manager_attr_t **dest_array, const globus_net_manager_attr_t *src_array) Copy an array of Network Manager attributes. void globus_net_manager_attr_array_delete (globus_net_manager_attr_t *attrs) Destroy an array of Network Manager attributes. globus_result_t globus_net_manager_attr_array_from_string (globus_net_manager_attr_t **attr, const char *scope, const char *attr_string) Parse an array of Network Manager attributes from a string. void globus_net_manager_attr_destroy (globus_net_manager_attr_t *attr) Destroy the contents of an attribute. globus_result_t globus_net_manager_attr_init (globus_net_manager_attr_t *attr, const char *scope, const char *name, const char *value) Initialize the contents of an attribute.</p><h3>Variables</h3><p>const globus_net_manager_attr_t globus_net_manager_null_attr = GLOBUS_NET_MANAGER_NULL_ATTR End of array value.</p><h2>Detailed Description</h2>
<p>Net Manager Attribute Management Functions.</p>

 <h2>Typedef Documentation</h2> <h3>typedef struct <b>globus_net_manager_attr_s</b> <b>globus_net_manager_attr_t</b></h3>
<p>Net Manager Attributes. The <b>globus_net_manager_attr_t</b> structure defines a scoped (attribute, value) tuple. The scope in most cases is either the name of the transport driver or the &quot;globus_net_manager&quot; scope, for attributes specific to the network manager implementation.</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_net_manager_attr_array_copy (<b>globus_net_manager_attr_t</b> ** dest_array, const <b>globus_net_manager_attr_t</b> * src_array)</h3>
<p>Copy an array of Network Manager attributes. This function performs a deep copy of array of net_manager attributes. The new array will be stored in the pointer passed to by the dest_array parameter. It will contain all entries in the array passed as the src_array, ending with the value <b>GLOBUS_NET_MANAGER_NULL_ATTR</b>.</p>

<p>The caller must free the array stored in *dest_array by calling globus_net_manager_attr_array_destroy().</p>

<p><b>Parameters</b></p>
<p><i>dest_array</i> A pointer to an array of attributes to be allocated and initialized.
<br/>
<i>src_array</i> An array of attributes to copy.</p>
<p><b>Returns</b></p>
<p>On error, the dest_array is set to NULL and this function returns an error object. Otherwise, this function returns GLOBUS_SUCCESS.</p> <h3>void globus_net_manager_attr_array_delete (<b>globus_net_manager_attr_t</b> * attrs)</h3>
<p>Destroy an array of Network Manager attributes. This function deletes an array of Network Manager attributes and all values contained within them. The array must be terminated by the value <b>GLOBUS_NET_MANAGER_NULL_ATTR</b>.</p>

<p><b>Parameters</b></p>
<p><i>attrs</i> A pointer to an array of attributes to be freed.</p> <h3>globus_result_t globus_net_manager_attr_array_from_string (<b>globus_net_manager_attr_t</b> ** attr, const char * scope, const char * attr_string)</h3>
<p>Parse an array of Network Manager attributes from a string. This function parses a string containing a list of attributes and creates a new array of Network Manager attribute values from it. The array is terminated by globus_net_manager_null_attr.</p>

<p>Attribute strings are formed by the regular expression</p>

<pre>    NAME=VALUE(;NAME=VALUE)*
</pre>
<p> <br/> The NAME and VALUE strings may contain any character except ; =, and the carriage return and newline characters.</p>

<p>The caller must free the array stored in *attr by calling globus_net_manager_attr_array_destroy().</p>

<p><b>Parameters</b></p>
<p><i>attr</i> A pointer to an array of attributes to be allocated and initialized.
<br/>
<i>scope</i> The string to be added as the scope value of the attributes.
<br/>
<i>attr_string</i> The string to be parsed.</p>
<p><b>Returns</b></p>
<p>On success, this function returns GLOBUS_SUCCESS. Otherwise, an error result is returned to the caller.</p> <h3>void globus_net_manager_attr_destroy (<b>globus_net_manager_attr_t</b> * attr)</h3>
<p>Destroy the contents of an attribute. This function frees the values contained in <b>attr</b> and reinitializes them to NULL. It <i>does not</i> free attr itself.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> Pointer to the attribute to destroy.</p> <h3>globus_result_t globus_net_manager_attr_init (<b>globus_net_manager_attr_t</b> * attr, const char * scope, const char * name, const char * value)</h3>
<p>Initialize the contents of an attribute. This function initializes <b>attr</b> and with copies of the values passed as the <b>scope</b>, <b>name</b>, and <b>value</b> parameters.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> Pointer to the attribute to initialize.
<br/>
<i>scope</i> Attribute scope
<br/>
<i>name</i> Attribute name
<br/>
<i>value</i> Attribute value</p>
<p><b>Returns</b></p>
<p>On error, 'attr' is set to NULL and this function returns an error object. Otherwise this function returns 'GLOBUS_SUCCESS'</p> <h2>Variable Documentation</h2> <h3>const <b>globus_net_manager_attr_t</b> globus_net_manager_null_attr = <b>GLOBUS_NET_MANAGER_NULL_ATTR</b></h3>
<p>End of array value. This value may be assigned to an element in an array of Network Manager attributes to terminate the array.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_net_manager from the source code.</p>
