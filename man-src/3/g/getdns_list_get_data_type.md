---

title: "getdns_list_get_data_type(3)"
name: "getdns_list_get_data_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_list_get_data_type/"
description: "getdns_list_get, getdns_list_get_bindata, getdns_list_get_data_type, getdns_list_get_dict, getdns_list_get_length, getdns_list_get_list, getdns_list_get_int – get a value by index from a getdns list"
---

<p><b>getdns_list_get,</b> <b>getdns_list_get_bindata,</b> <b>getdns_list_get_data_type,</b> <b>getdns_list_get_dict,</b> <b>getdns_list_get_length,</b> <b>getdns_list_get_list,</b> <b>getdns_list_get_int</b> -- get a value by index from a getdns list</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_list_get_bindata (getdns_list *this_list,</p><pre><code>size_t index,
getdns_bindata **answer)</code></pre><p>getdns_return_t getdns_list_get_data_type (getdns_list *this_list,</p><pre><code>size_t index,
getdns_data_type *answer)</code></pre><p>getdns_return_t getdns_list_get_dict (getdns_list *this_list,</p><pre><code>size_t index,
getdns_dict **answer)</code></pre><p>getdns_return_t getdns_list_get_length (getdns_list *this_list,</p><pre><code>size_t *answer)</code></pre><p>getdns_return_t getdns_list_get_list (getdns_list *this_list,</p><pre><code>size_t index,
getdns_list **answer)</code></pre><p>getdns_return_t getdns_list_get_int (getdns_list *this_list,</p><pre><code>size_t index,
uint32_t *answer)</code></pre><h2>DESCRIPTION</h2>
<p>The getdns_list type is used to manage heterogeneous lists in which the objects are each one of the data types:</p>
<p><br/>
getdns_bindata
<br/>
getdns_dict
<br/>
getdns_list
<br/>
uint32_t</p>

<p><i>this_list</i> the list from which to retrieve the object</p>
<p><i>index</i> the numeric index (0 based) of the item in the list you would like copied to answer</p>
<p><i>answer</i> a copy of the object in the list is placed in answer, the caller is responsible for freeing the storage associated with that object by calling the appropriate destroy function.</p>
 <h2>RETURN VALUES</h2>
<p>Upon successful completion the functions return <b>GETDNS_RETURN_GOOD</b> , otherwise the following error values are returned:</p>
<p><b>GETDNS_RETURN_GENERIC_ERROR</b> if this_list is not a valid list</p>
<p><b>GETDNS_RETURN_NO_SUCH_LIST_ITEM</b> if index is out of range</p>
<p><b>GETDNS_RETURN_WRONG_TYPE_REQUESTED</b> if the requested data type doesn't match the contents of the indexed argument</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_address/">getdns_address</a></b>(3), <b><a href="/docs/linux/man/3-getdns_dict/">getdns_dict</a></b>(3), <b><a href="/docs/linux/man/3-getdns_general/">getdns_general</a></b>(3), <b><a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3),</p>
