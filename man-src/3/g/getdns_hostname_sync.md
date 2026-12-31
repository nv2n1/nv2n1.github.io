---

title: "getdns_hostname_sync(3)"
name: "getdns_hostname_sync"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_hostname_sync/"
description: "getdns_hostname, getdns_hostname_sync – get hostname by address"
---

<p><b>getdns_hostname,</b> <b>getdns_hostname_sync</b> -- get hostname by address</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_hostname (getdns_context *context,</p><pre><code>getdns_dict *address,
getdns_dict *extensions,
void *userarg,
getdns_transaction_t *transaction_id,
getdns_callback_t callbackfn)</code></pre><p>getdns_return_t getdns_hostname_sync (getdns_context *context,</p><pre><code>getdns_dict *address,
getdns_dict *extensions,
getdns_dict **response)</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a>(3) and getdns_hostname_sync functions provide public entry points into the getdns API library to retrieve the host name given an address.</p>

<p><i>context</i> A pointer to the previously created DNS context that is to be used with this DNS request. see getdns_context (3)</p>

<p><i>address</i> a getdns_dict structure containing two names: address_type (whose value is bindata and is either &quot;IPv4&quot; or &quot;IPv6&quot;) and address_data whose value is bindata</p>

<p><i>extensions</i> extensions for this request, NULL if no extensions, see libgetdns (3) for a detailed description of extensions</p>

<p><i>userarg</i> returned to the callback function untouched, can be NULL</p>

<p><i>transaction_id</i> populated by the API and used to identify the callback (for example to getdns_cancel_callback), can be NULL, set to 0 if the function fails</p>

<p><i>callbackfn</i> non-NULL pointer to a callback function defined by the application, typically used to process the response. Only the asynchronous signature accepts a callback function, the synchronous signature does not include a callback. See libgetdns (3) for a more detailed discussion of callback functions.</p>

<p><i>response</i> A getdns_dict type is returned in response and always contains at least three names: replies_full (a list containing the DNS response as binary data), replies_tree (a list containing the parsed DNS response data) and status (an int). The storage associated with this must be freed by a call to getdns_free_sync_request_memory (3).</p>
 <h2>RETURN VALUES</h2>
<p>Upon successful completion the functions return <b>GETDNS_RETURN_GOOD</b> , otherwise the following error values are returned:</p>

<p><b>GETDNS_RETURN_BAD_CONTEXT</b> if the context pointer is invalid or the context has internal deficiencies</p>
<p><b>GETDNS_RETURN_BAD_DOMAIN_NAME</b> if the domain name passed to the function is invalid</p>
<p><b>GETDNS_RETURN_EXTENSION_MISFORMAT</b> if the data type specified in one or more of the extensions does not match the specifications</p>
<p><b>GETDNS_RETURN_GENERIC_ERROR</b> if some problem was encountered in the function not addressed by one of the more specific return codes</p>
<p><b>GETDNS_RETURN_INVALID PARAMETER</b> if one or more parameters has an invalid value</p>
<p><b>GETDNS_RETURN_MEMORY_ERROR</b> if unable to allocate the memory required</p>
<p><b>GETDNS_RETURN_NO_SUCH_EXTENSION</b> if one or more of the strings specified in the extensions are not valid</p>
<p>The values of status included in the response parameter are:</p>

<p><b>GETDNS_RESPSTATUS_GOOD</b> if at least one response was returned</p>
<p><b>GETDNS_RESPSTATUS_NO_NAME</b> if queries for the name yielded all negative responses</p>
<p><b>GETDNS_RESPSTATUS_ALL_TIMEOUT</b> if all queries for the name timed out</p>
<p><b>GETDNS_RESPSTATUS_NO_SECURE_ANSWERS</b> if only secure replies accepted (per context) and at least one response was received but no DNS responses were secure through DNSSEC</p>

<p>For a more detailed explanation of the response object see <i>libgetdns</i> (3)</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>FILES</h2>
<p>/etc/hosts <br/> /etc/resolv.conf</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_context/">getdns_context</a></b>(3), <b>getdns_free_sync_request_memory</b>(3), <b><a href="/docs/linux/man/3-getdns_general/">getdns_general</a></b>(3), <b><a href="/docs/linux/man/3-getdns_address/">getdns_address</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3),</p>
