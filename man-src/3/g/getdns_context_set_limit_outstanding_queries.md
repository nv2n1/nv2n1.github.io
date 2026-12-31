---

title: "getdns_context_set_limit_outstanding_queries(3)"
name: "getdns_context_set_limit_outstanding_queries"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_context_set_limit_outstanding_queries/"
description: "getdns_context_set_limit_outstanding_queries – getdns context manipulation routines"
---

<p><b>getdns_context_set_append_name,</b> <b>getdns_context_set_context_update_callback,</b> <b>getdns_context_set_dns_root_servers,</b> <b>getdns_context_set_dns_transport,</b> <b>getdns_context_set_dnssec_trust_anchors,</b> <b>getdns_context_set_dnssec_allowed_skew,</b> <b>getdns_context_set_follow_redirects,</b> <b>getdns_context_set_limit_outstanding_queries,</b> <b>getdns_context_set_namespaces,</b> <b>getdns_context_set_resolution_type,</b> <b>getdns_context_set_suffix,</b> <b>getdns_context_set_timeout,</b> -- getdns context manipulation routines</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_context_set_append_name (getdns_context_t context,</p><pre><code>getdns_append_name_t when_to_append)</code></pre><p>getdns_return_t getdns_context_set_context_update_callback (getdns_context_t context,</p><pre><code>(*callback)(struct getdns_context *context, uint16_t changed_item))</code></pre><p>getdns_return_t getdns_context_set_dns_root_servers (getdns_context_t context,</p><pre><code>getdns_list *root_addresses)</code></pre><p>getdns_return_t getdns_context_set_dns_transport (getdns_context_t context,</p><pre><code>uint16_t transport)</code></pre><p>getdns_return_t getdns_contet_set_dnssec_allowed_skew (getdns_context *context,</p><pre><code>uint32_t skew_seconds)</code></pre><p>getdns_return_t getdns_contet_set_dnssec_trust_anchors (getdns_context *context,</p><pre><code>getdns_list *trust_anchors)</code></pre><p>getdns_return_t getdns_context_set_follow_redirects (getdns_context_t context,</p><pre><code>getdns_redirects_t followredir)</code></pre><p>getdns_return_t getdns_context_set_limit_outstanding_queries (getdns_context_t context,</p><pre><code>uint16_t limit)</code></pre><p>getdns_return_t getdns_context_set_namespaces (getdns_context_t context,</p><pre><code>size_t namespace_count,
uint16_t *namespaces)</code></pre><p>getdns_return_t getdns_context_set_resolution_type (getdns_context_t context,</p><pre><code>uint16_t restype)</code></pre><p>getdns_return_t getdns_context_set_suffix (getdns_context *context,</p><pre><code>getdns_list *suffixes)</code></pre><p>getdns_return_t getdns_context_set_timeout (getdns_context_t context,</p><pre><code>uint16_t timeout)</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to manipulate a previously allocated and initialized context, see getdns_context (3) for more details on the functions used to allocate, initialized and destroy contexts and for a more detailed discussion of the getdns_context in general.</p>

<p><b>getdns_context_set_append_name</b> Specifies whether to append a suffix supplied via getdns_context_set_suffix (3) to the query string before the API starts resolving a name.</p>

<p><b>getdns_context_set_context_update_callback</b> sets a function that will be called if changes to the system files (for example /etc/resolv.conf and /etc/hosts).</p>

<p><b>getdns_context_set_dns_transport</b> specifies the transport used for DNS lookups, the default is to use UDP and fall back to TCP as needed.</p>

<p><b>getdns_context_set_dnssec_trust_anchors</b> allows the caller to specify trust anchors as alternatives to the default trust anchors</p>

<p><b>getdns_context_set_dnssec_allowed_skew</b> set the number of seconds skew allowed in either direction when checking an RRSIGs expiration and inception fields, the default is 0.</p>

<p><b>getdns_context_set_limit_outstanding_queries</b> specifies the maximum number of outstanding DNS queries, the API will queue queries over this limit until current queries are answers and will then automatically issue the queries on the queue.</p>

<p><b>getdns_context_set_dns_root_servers</b> provides an alternate set of addresses to use to look up the top level domains. The default (if this function is not called) is the list of IANA root servers (think of this as the root hints).</p>

<p><b>getdns_context_set_follow_redirects</b> specifies whether or not DNS queries follow redirects (CNAME and DNAME), the default behavior is to follow redirects and return the eventual target.</p>

<p><b>getdns_context_set_namespaces</b> sets the namespaces to be used by the resolver, the default is DNS and then local files. Future implementations will support netbios, mdns, and nis.</p>

<p><b>getdns_context_set_resolution_type</b> specifies whether DNS queries are performed with non-recursive lookups or as a stub resolver.</p>

<p><b>getdns_context_set_suffix</b> Append suffixes to domain names prior to executing the lookup based on getdns_context_set_append_name.</p>

<p><b>getdns_context_set_timeout</b> specifies the number of milliseconds the API will wait for a response.</p>

<p><i>context</i> a previously allocated and initialized getdns_context</p>

<p><i>callback</i> a callback function that will be called when changes are made to the system files (/etc/resolv.conf and /etc/hosts) for contexts created with set_from_os = 1. When this function is called the changed_item parameter indicates which item in the context has changed.</p>

<p><i>root_addresses</i> This is a list of getdns_dict types that each identify a single root server to use to look up top level domains. Each dictionary includes two names, <i>address_type</i> , a bindata containing the string &quot;IPv4&quot; or &quot;IPv6&quot; and <i>address_data</i> a bindata containing the IP address.</p>

<p><i>transport</i> may be one of GETDNS_CONTEXT_UDP_FIRST_AND_FALL_BACK_TO_TCP, GETDNS_CONTEXT_UDP_ONLY, GETDNS_CONTEXT_TCP_ONLY, GETDNS_CONTEXT_TCP_ONLY_KEEP_CONNECTIONS_OPEN. If you need more information on what each of these means reread the mnemonic and take a guess ;)</p>

<p><i>followredir</i> If set to GETDNS_REDIRECTS_FOLLOW (the default) then the eventual target of the redirect is returned. If set to GETDNS_REDIRECTS_DO_NOT_FOLLOW then the CNAME or DNAME is returned and NOT the eventual target.</p>

<p><i>limit</i> the maximum number of concurrent outstanding (unanswered) DNS queries, if exceeded the API will queue queries and issue them as the number of outstanding queries drops. A value of 0 indicates that there is no limit.</p>

<p><i>namespaces</i> The namespaces array contains an ordered list of namespaces that will be queried. Important: this context setting is ignored for the getdns_general and getdns_general_sync functions; it is used for the other functions. The values are GETDNS_CONTEXT_NAMESPACE_DNS, GETDNS_CONTEXT_NAMESPACE_LOCALNAMES, GETDNS_CONTEXT_NAMESPACE_NETBIOS, GETDNS_CONTEXT_NAMESPACE_MDNS, and GETDNS_CONTEXT_NAMESPACE_NIS. When a normal lookup is done, the API does the lookups in the order given and stops when it gets the first result; a different method with the same result would be to run the queries in parallel and return when it gets the first result. Because lookups might be done over different mechanisms because of the different namespaces, there can be information leakage that is similar to that seen with getaddrinfo(). The default is determined by the OS.</p>

<p><i>restype</i> can be set to either GETDNS_CONTEXT_RECURSIVE (the default) or GETDNS_CONTEXT_STUB (requires that forwarders be specified by the caller).</p>

<p><i>seconds_skew</i> the number of seconds skew allowed in either direction when checking an RRSIGs expiration and inception fields.</p>

<p><i>suffixes</i> A list of bindatas that are strings that are to be appended based on getdns_context_set_append_name. The values here follow the rules in section 2.1 of RFC 4343 to allow non-ASCII octets and special characters in labels.</p>

<p><i>timeout</i> the number of milliseconds the API will wait for a response, after which the callback will be invoked (or the synchronous function will return) with a timeout error.</p>

<p><i>trust_anchors</i> list of bindatas that are the DNSSEC trust anchors expressed as RDATA from the DNSKEY resource records, the default are supplied by the IANA root.</p>

<p><i>when_to_append</i> The value is</p> <ul> <li>GETDNS_APPEND_NAME_ALWAYS,</li> <li>GETDNS_APPEND_NAME_ONLY_TO_SINGLE_LABEL_AFTER_FAILURE,</li> <li>GETDNS_APPEND_NAME_ONLY_TO_MULTIPLE_LABEL_NAME_AFTER_FAILURE, or</li> <li>GETDNS_APPEND_NAME_NEVER.</li>
</ul>  <h2>RETURN VALUES</h2>
<p>Upon successful completion the functions return <b>GETDNS_RETURN_GOOD</b> , otherwise the following error values are returned:</p>

<p><b>GETDNS_RETURN_BAD_CONTEXT</b> if the context pointer is invalid</p>
<p><b>GETDNS_RETURN_CONTEXT_UPDATE_FAIL</b> if there was a problem updating the context</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>FILES</h2>
<p>/etc/hosts <br/> /etc/resolv.conf</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3), <b><a href="/docs/linux/man/3-getdns_address/">getdns_address</a></b>(3), <b><a href="/docs/linux/man/3-getdns_address_sync/">getdns_address_sync</a></b>(3), <b><a href="/docs/linux/man/3-getdns_context/">getdns_context</a></b>(3), <b><a href="/docs/linux/man/3-getdns_general/">getdns_general</a></b>(3), <b><a href="/docs/linux/man/3-getdns_general_sync/">getdns_general_sync</a></b>(3), <b><a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a></b>(3), <b><a href="/docs/linux/man/3-getdns_hostname_sync/">getdns_hostname_sync</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3), <b><a href="/docs/linux/man/3-getdns_service_sync/">getdns_service_sync</a></b>(3).</p>
