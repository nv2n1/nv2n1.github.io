---

title: "getdns_list_set_bindata(3)"
name: "getdns_list_set_bindata"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_list_set_bindata/"
description: "getdns_list_set, getdns_list_set_bindata, getdns_list_set_dict, getdns_list_set_int, getdns_list_set_list – set a value by index from a getdns list"
---

<p><b>getdns_list_set,</b> <b>getdns_list_set_bindata,</b> <b>getdns_list_set_dict,</b> <b>getdns_list_set_int,</b> <b>getdns_list_set_list,</b> -- set a value by index from a getdns list</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_list_set_bindata (getdns_list *this_list,</p><pre><code>size_t index,
getdns_bindata *child_bindata)</code></pre><p>getdns_return_t getdns_list_set_dict (getdns_list *this_list,</p><pre><code>size_t index,
getdns_dict *child_dict)</code></pre><p>getdns_return_t getdns_list_set_int (getdns_list *this_list,</p><pre><code>size_t index,
uint32_t child_uint32_t)</code></pre><p>getdns_return_t getdns_list_set_list (getdns_list *this_list,</p><pre><code>size_t index,
getdns_list *child_list)</code></pre><h2>DESCRIPTION</h2>
<p>The getdns_list type is used to manage a heterogeneous indexed list of values that include:</p>
<p><br/>
getdns_bindata
<br/>
getdns_dict
<br/>
getdns_list
<br/>
uint32_t</p>

<p><i>this_list</i> the list in which to add/update the indexed item</p>
<p><i>index</i> the index whose associated value is to be set. If the index exists in the list the value associated with that index is replaced, if the index does not exist in the list a new item is added to the list at the specified index.</p>
<p><i>child_bindata</i> <i>child_dict</i> <i>child_list</i> <i>child_uint32</i> value to assign the indexed element</p>
 <h2>RETURN VALUES</h2>
<p>Upon successful completion the functions return <b>GETDNS_RETURN_GOOD</b> , otherwise the following error values are returned:</p>
<p><b>GETDNS_RETURN_NO_SUCH_LIST_ITEM</b> if the index is out of range</p>
<p><b>GETDNS_RETURN_GENERIC_ERROR</b> if this_list is not a valid list</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_address/">getdns_address</a></b>(3), <b><a href="/docs/linux/man/3-getdns_list/">getdns_list</a></b>(3), <b><a href="/docs/linux/man/3-getdns_list_get/">getdns_list_get</a></b>(3), <b><a href="/docs/linux/man/3-getdns_general/">getdns_general</a></b>(3), <b><a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3),</p>
