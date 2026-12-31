---

title: "getdns_dict_set_bindata(3)"
name: "getdns_dict_set_bindata"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_dict_set_bindata/"
description: "getdns_dict_set, getdns_dict_set_bindata, getdns_dict_set_dict, getdns_dict_set_int, getdns_dict_set_list – set a value by name in a getdns dict"
---

<p><b>getdns_dict_set,</b> <b>getdns_dict_set_bindata,</b> <b>getdns_dict_set_dict,</b> <b>getdns_dict_set_int,</b> <b>getdns_dict_set_list,</b> -- set a value by name in a getdns dict</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_dict_set_bindata (getdns_dict *this_dict,</p><pre><code>char *name,
getdns_bindata *child_bindata)</code></pre><p>getdns_return_t getdns_dict_set_dict (getdns_dict *this_dict,</p><pre><code>char *name,
getdns_dict *child_dict)</code></pre><p>getdns_return_t getdns_dict_set_int (getdns_dict *this_dict,</p><pre><code>char *name,
uint32_t child_uint32_t)</code></pre><p>getdns_return_t getdns_dict_set_list (getdns_dict *this_dict,</p><pre><code>char *name,
getdns_list *child_list)</code></pre><h2>DESCRIPTION</h2>
<p>The getdns_dict type is used to manage name/value pairs in which the names are strings and the data types of the values are heterogeneous and include</p>
<p><br/>
getdns_bindata
<br/>
getdns_dict
<br/>
getdns_list
<br/>
uint32_t</p>

<p><i>this_dict</i> the dictionary in which to add/update the name/value pair</p>
<p><i>name</i> the name whose associated value is to be set. If the name exists in the dictionary the value associated with that name is replaced, if the name does not exist in the dictionary a new item is added to the dictionary.</p>
<p><i>child_bindata</i> <i>child_dict</i> <i>child_list</i> <i>child_uint32</i> value to assign the name</p>
 <h2>RETURN VALUES</h2>
<p>Upon successful completion the functions return <b>GETDNS_RETURN_GOOD</b> , otherwise the following error values are returned:</p>
<p><b>GETDNS_RETURN_GENERIC_ERROR</b> if this_dict is not a valid dictionary</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_address/">getdns_address</a></b>(3), <b><a href="/docs/linux/man/3-getdns_dict/">getdns_dict</a></b>(3), <b><a href="/docs/linux/man/3-getdns_dict_get/">getdns_dict_get</a></b>(3), <b><a href="/docs/linux/man/3-getdns_general/">getdns_general</a></b>(3), <b><a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3)</p>
