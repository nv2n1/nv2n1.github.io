---

title: "getdns_general_sync(3)"
name: "getdns_general_sync"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_general_sync/"
description: "getdns_general, getdns_general_sync – do a getdns DNS lookup"
---

<p><b>getdns_general,</b> <b>getdns_general_sync</b> -- do a getdns DNS lookup</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_general (getdns_context *context,</p><pre><code>const char *name,
uint16_t request_type
getdns_dict *extensions,
void *userarg,
getdns_transaction_t *transaction_id,
getdns_callback_t callbackfn)</code></pre><p>getdns_return_t getdns_general_sync (getdns_context *context,</p><pre><code>const char *name,
uint16_t request_type
getdns_dict *extensions,
getdns_dict **response)</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/3-getdns_general/">getdns_general</a>(3) and getdns_general_sync functions provide public entry points into the getdns API library to retrieve any valid responses to a query from the DNS (note that other namespaces in the context are not used). Most typical use cases for applications are probably satisfied via calls to <a href="/docs/linux/man/3-getdns_address/">getdns_address</a>(3) which would replace <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3).</p>

<p><i>context</i> A pointer to the previsouly created DNS context that is to be used with this DNS request. see getdns_context (3)</p>

<p><i>name</i> The ASCII-based domain name looked up as a string. This can also be an IPv4 or IPv6 address for request types that take addresses instead of domain names, such as PTR. The values here follow the rules in section 2.1 of RFC 4343 to allow non-ASCII octets and special characters in labels.</p>

<p><i>request_type</i> Specifies the RRtype for the query; the RRtype numbers are listed in the IANA registry. For example, to get the NS records, request_type would be 2. The API also has defined macros for most of the RRtypes by name; the definition names all start with &quot;GETDNS_RRTYPE_&quot;. For example, to get the NS records, you can also set the request_type to GETDNS_RRTYPE_NS.</p>

<p><i>extensions</i> extensions for this request, NULL if no extensions, see libgetnds (3) for a detailed description of extensions</p>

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
 <h2>REQUEST TYPES</h2>
<p>This is a list of the most common request types, a full list of request types in more detail is available at http://www.iana.org/assignments/dns-parameters/dns-parameters.xml</p>
 <dl> 
<dt><b>A</b></dt> 
<dd>Host address</dd> 
<dt><b>AAAA</b></dt> 
<dd>IPv6 address</dd> 
<dt><b>CAA</b></dt> 
<dd>Certificate Authority Authorization</dd> 
<dt><b>CNAME</b></dt> 
<dd>Canonical name for an alias</dd> 
<dt><b>DLV</b></dt> 
<dd>DNSSEC lookaside validation</dd> 
<dt><b>DNAME</b></dt> 
<dd>DNAME</dd> 
<dt><b>DS</b></dt> 
<dd>Delegation signer</dd> 
<dt><b>HINFO</b></dt> 
<dd>Host information</dd> 
<dt><b>KEY</b></dt> 
<dd>Security key</dd> 
<dt><b>MINFO</b></dt> 
<dd>Mailbox or mail list information</dd> 
<dt><b>MX</b></dt> 
<dd>Mail exchange</dd> 
<dt><b>NS</b></dt> 
<dd>Authoritative name server</dd> 
<dt><b>NSEC</b></dt> 
<dd>Next secure record</dd> 
<dt><b>NSEC3</b></dt> 
<dd>Next secure record (hashed)</dd> 
<dt><b>NSEC3PARAM</b></dt> 
<dd>NSEC3PARAM</dd> 
<dt><b>PTR</b></dt> 
<dd>Domain name pointer</dd> 
<dt><b>RRSIG</b></dt> 
<dd>Signature for a record set</dd> 
<dt><b>SIG</b></dt> 
<dd>Security signature</dd> 
<dt><b>SOA</b></dt> 
<dd>Marks the start of a zone of authority</dd> 
<dt><b>SRV</b></dt> 
<dd>Server selection</dd> 
<dt><b>TA</b></dt> 
<dd>DNSSEC trust authorities</dd> 
<dt><b>TKEY</b></dt> 
<dd>Transaction key</dd> 
<dt><b>TLSA</b></dt> 
<dd>TLSA</dd> 
<dt><b>TSIG</b></dt> 
<dd>Transaction signature</dd> 
<dt><b>TXT</b></dt> 
<dd>Text strings</dd>
</dl>  <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>FILES</h2>
<p>/etc/hosts <br/> /etc/resolv.conf</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_address/">getdns_address</a></b>(3), <b><a href="/docs/linux/man/3-getdns_context/">getdns_context</a></b>(3), <b>getdns_free_sync_request_memory</b>(3), <b><a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3),</p>
