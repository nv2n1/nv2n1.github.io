---

title: "getdns_dict_get_data_type(3)"
name: "getdns_dict_get_data_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_dict_get_data_type/"
description: "getdns_dict_get, getdns_dict_get_bindata, getdns_dict_get_data_type, getdns_dict_get_dict, getdns_dict_get_int, getdns_dict_get_list, getdns_dict_get_names – get value by name from a getdns dict"
---

<p><b>getdns_dict_get,</b> <b>getdns_dict_get_bindata,</b> <b>getdns_dict_get_data_type,</b> <b>getdns_dict_get_dict,</b> <b>getdns_dict_get_int,</b> <b>getdns_dict_get_list,</b> <b>getdns_dict_get_names</b> -- get value by name from a getdns dict</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_dict_get_bindata (getdns_dict *this_dict,</p><pre><code>char *name,
getdns_bindata **answer)</code></pre><p>getdns_return_t getdns_dict_get_data_type (getdns_dict *this_dict,</p><pre><code>char *name,
getdns_data_type *answer)</code></pre><p>getdns_return_t getdns_dict_get_dict (getdns_dict *this_dict,</p><pre><code>char *name,
getdns_dict **answer)</code></pre><p>getdns_return_t getdns_dict_get_int (getdns_dict *this_dict,</p><pre><code>char *name,
uint32_t *answer)</code></pre><p>getdns_return_t getdns_dict_get_list (getdns_dict *this_dict,</p><pre><code>char *name,
getdns_list **answer)</code></pre><p>getdns_return_t getdns_dict_get_names (getdns_dict *this_dict,</p><pre><code>getdns_list **answer)</code></pre><h2>DESCRIPTION</h2>
<p>The getdns_dict type is used to manage name/value pairs in which the names are strings and the data types of the values are heterogeneous and include</p>
<p><br/>
getdns_bindata
<br/>
getdns_dict
<br/>
getdns_list
<br/>
uint32_t</p>

<p><i>this_dict</i> the dictionary from which to retrieve the list of names</p>
<p><i>name</i> the name whose associated value is to be returned in answer</p>
<p><i>answer</i> the list of all names in the dictionary, note that the caller must free storage allocated to the list via a call to <b><a href="/docs/linux/man/3-getdns_list_destroy/">getdns_list_destroy</a>(3)</b></p>
 <h2>RETURN VALUES</h2>
<p>Upon successful completion the functions return <b>GETDNS_RETURN_GOOD</b> , otherwise the following error values are returned:</p>
<p><b>GETDNS_RETURN_GENERIC_ERROR</b> if this_dict is not a valid dictionary</p>
<p><b>GETDNS_RETURN_NO_SUCH_DICT_NAME</b> if the name argument doesn't exist in the dictionary</p>
<p><b>GETDNS_RETURN_WRONG_TYPE_REQUESTED</b> if the requested data type doesn't match the contents of the indexed argument or name</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_address/">getdns_address</a></b>(3), <b><a href="/docs/linux/man/3-getdns_dict/">getdns_dict</a></b>(3), <b><a href="/docs/linux/man/3-getdns_dict_set/">getdns_dict_set</a></b>(3), <b><a href="/docs/linux/man/3-getdns_general/">getdns_general</a></b>(3), <b><a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a></b>(3), <b><a href="/docs/linux/man/3-getdns_list/">getdns_list</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3),</p>
