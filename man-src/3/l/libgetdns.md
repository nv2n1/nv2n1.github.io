---

title: "libgetdns(3)"
name: "libgetdns"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libgetdns/"
description: "libgetdns – an implementation of a modern asynchronous DNS API by and for application developers"
---

<p>libgetdns -- an implementation of a modern asynchronous DNS API by and for application developers</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<p>libgetdns</p><p>This man page describes the getdns library, the general concepts behind the API and some of the common elements of the public interface to the library. Each of the public entry points and more complex data types are captured in separate man pages.</p><h2>DESCRIPTION</h2>
<p>getdns is modern asynchronous DNS API intended to be useful to application developers and operating system distributors as a way of making all types of DNS information easily available in many types of programs. The major features of this new API are:</p>

<p><br/> Full support for event-driven programming
<br/> Supports DNSSEC in multiple ways
<br/> Mirroring of the resolution in getaddrinfo()
<br/> Easily supports all RRtypes, even those yet to be defined</p>

<p>Each of the entry points is offered with both asynchronous and synchronous signatures. The asynchronous functions rely on event handling and callback via libevent. Functions are thread safe.</p>

<p>A context structure maintains DNS query and response data and is used to maintain state during calls to the public entry points.</p>

<p>The project page for this implementation is at</p>
<dl> 
 
<dd>http://getdnsapi.net  </dd>
</dl>
<p>The specification is maintained at</p>
<dl> 
 
<dd>http://getdnsapi.net/spec  </dd>
</dl>
<p>The git repository for this implementation is at</p>
<dl> 
 
<dd>http://github.com/getdnsapi/getdns  </dd>
</dl> <h2>DATA STRUCTURES</h2>
<p>The API uses a few data structures to pass data into and return data from the public entry points.</p>

<dl> 
<dt>list</dt> 
<dd>an ordered list, the members of the list can be any of the four data types.</dd> 
<dt>dict</dt> 
<dd>a name-value pair. The name is a string literal, and the value can be any of the four data types. The order of the name-value pairs in a dict is not important.</dd> 
<dt>int</dt> 
<dd>an integer compatible with uint32_t.</dd> 
<dt>bindata</dt> 
<dd>a struct used to hold binary data defined as { size_t size; uint8_t *binary_stuff; }.  </dd>
</dl> <h2>ASYNCHRONOUS USE</h2>
<p>The getdns specification emphasizes the asynchronous nature of the API and allows implementations to define their own approach. This page documents this implementation's decisions and facilities provided to the developer.</p>

<p>This implementation provides asynchronous support via the following mechanisms:</p>

<p>File Descriptor Polling
<br/>
Event Loop Integrations:</p><p>libevent
<br/>
libuv
<br/>
libev</p><p>Custom Event Loop Integrations</p>

<p>All functions and types discussed in this page are declared in getdns_extra.h</p>
 <h3>Build-in Event loop</h3>
<p>The library has an built in event loop that can be used if none of the extensions for external event loops are used. The library will execute requests and dispatch callbacks with a call to <i>getdns_context_run().</i> If an event loop extension is used, this will run the extension's eventloop.</p>

<p>void getdns_context_run(getdns_context *context)</p>
<p>Run the context's event loop until nothing more to do.</p>

<p>uint32_t getdns_context_get_num_pending_requests(getdns_context* context, struct timeval* next_timeout)</p>
<p>Get the number of outstanding asynchronous requests for a given context as well as the the amount of time until the next timeout. The next_timeout struct can be NULL. If supplied and the number of outstanding requests is &gt; 0, then the timeout represents the relative time until the next timeout.</p>

<p>getdns_return_t getdns_context_process_async(getdns_context* context)</p>
<p>Inform the context to process its outstanding requests. Users should call this when either a timeout has occurred or the file descriptor signals that it is ready. User callbacks are fired during this call.</p>
 <h3>Included Event Loop Integrations</h3>
<p>A number of applications achieve asynchronous behavior by leveraging event loop abstraction libraries. If the build system discovers a supported event loop, the event loop extension is built in addition to the getdns library. Extensions are built as an additional shared library. The following event loop libraries are supported:</p>
<p><b>libevent1 and libevent2</b></p>

<p>The libevent extension allows a context to attach to a event_base. The event loop is then run like any other application using libevent via event_base_dispatch or event_base_loop and expect getdns callbacks to fire.</p>

<p>Note that if both libevent1 and libevent2 reside on system, the extension uses libevent2.</p>

<p>Extension library: libgetdns_ext_event.[shared_lib_ext]
<br/>
Extension header: getdns/getdns_ext_libevent.h</p>
<p><b>libuv</b></p>

<p>The libuv extension allows a context to attach to a uv_loop_s. The event loop can then be run like any other application using libuv via uv_run and expect getdns callbacks to fire.</p>

<p>Extension library: libgetdns_ext_uv.[shared_lib_ext]
<br/>
Extension header: getdns_ext_libuv.h</p>
<p><b>libev</b></p>

<p>The libev extension allows a context to attach to a ev_loop. The event loop can then be run like any other application using libev via ev_run and expect getdns callbacks to fire.</p>

<p>Extension library: libgetdns_ext_ev.[shared_lib_ext]
<br/>
Extension header: getdns_ext_libev.h</p>
 <h3>getdns_context event loop extension functions</h3>
<p>The following are functions used by the extension entry point to attach to a particular context.</p>

<p>The application sets an event loop extension on a context. The extension_data is optional data that is passed into the extension methods. If an event loop is already set on a context then it is cleaned up. All outstanding requests are also canceled.</p>

<dl> 
 
<dd>getdns_return_t getdns_extension_set_eventloop(struct getdns_context* context, getdns_eventloop_extension* extension, void* extension_data);  </dd>
</dl>
<p>The application gets the extension data associated with a context.</p>

<dl> 
 
<dd>void* getdns_context_get_extension_data(struct getdns_context* context);  </dd>
</dl>
<p>When no more work must be done the application detaches an event loop from a context</p>

<dl> 
 
<dd>getdns_return_t getdns_extension_detach_eventloop(struct getdns_context* context);   </dd>
</dl> <h2>SYNCHRONOUS USE</h2>
<p>There are four synchronous functions parallel to the four getdns async functions, except that there is no callback parameter. When an application calls one of these synchronous functions, the API gathers all the required information and then returns the result. The value returned is exactly the same as the response returned in the callback if you had used the async version of the function.</p>

<p>When you are done with the data in the response, call getdns_free_sync_request_memory so that the API can free the memory from its internal pool.</p>
 <h2>EXTENSIONS</h2>
<p>Applications may populate an extension dictionary when making a call to the public entry points. To use an extension add it to the extension dictionary prior to making the call to the public entry point and set the value depending on the behavior you expect. These extensions include:</p>

<p>&quot;dnssec_return_status&quot; (int)</p>
<p>Set to GETDNS_EXTENSION_TRUE to include the DNSSEC status for each DNS record in the replies_tree</p>

<p>&quot;dnssec_return_only_secure&quot; (int)</p>
<p>Set to GETDNS_EXTENSION_TRUE to cause only records that the API can validate as secure with DNSSEC to be returned in the <i>replies_tree</i> and <i>replies_full lists</i></p>

<p>&quot;dnssec_return_validation_chain&quot; (int)</p>
<p>Set to GETDNS_EXTENSION_TRUE to cause the set of additional DNSSEC-related records needed for validation to be returned in the response object as the list named <i>additional_dnssec</i> at the top level of the response object</p>

<p>&quot;return_both_v4_and_v6&quot; (int)</p>
<p>Set to GETDNS_EXTENSION_TRUE to cause the results of both A and AAAA records for the queried name to be included in the response object.</p>

<p>&quot;add_opt_parameters&quot; (dict)</p>
<p>TBD (complicated)</p>

<p>&quot;add_warning_for_bad_dns&quot;</p>
<p>Set to GETDNS_EXTENSION_TRUE to cause each reply in the <i>replies_tree</i> to contain an additional name whose data type is a list, <i>bad_dns</i> which contains zero or more ints that indicate the types of bad DNS found in the reply.</p>
<p><br/>
GETDNS_BAD_DNS_CNAME_IN_TARGET: query type does not allow a CNAME pointed to a CNAME
<br/>
GETDNS_BAD_DNS_ALL_NUMERIC_LABEL: one or more labels is all numeric
<br/>
GETDNS_BAD_DNS_CNAME_RETURNED_FOR_OTHER_TYPE: query type for other than CNAME returned a CNAME</p>

<p>&quot;specify_class&quot; (int)</p>
<p>Set to the DNS class number (other than Internet (IN) class desired in query.</p>

<p>&quot;return_call_reporting&quot; (int)</p>
<p>Set to GETDNS_EXTENSION_TRUE to add the name <i>call_reporting</i> (list) to the top level of the response object that includes a dict for each call made to the API. TBD: more detail</p>

<p>This implementation of the getdns API is licensed under the BSD license.</p>
 <h2>DNSSEC</h2>
<p>If an application wants the API to do DNSSEC validation for a request, it must set one or more DNSSEC-related extensions. Note that the default is for none of these extensions to be set and the API will not perform DNSSEC. Note that getting DNSSEC results can take longer in a few circumstances.</p>

<p>To return the DNSSEC status for each DNS record in the replies_tree list, use the dnssec_return_status extension. The extension's value (an int) is set to GETDNS_EXTENSION_TRUE to cause the returned status to have the name dnssec_status (an int) added to the other names in the record's dict (&quot;header&quot;, &quot;question&quot;, and so on). The values for that name are GETDNS_DNSSEC_SECURE, GETDNS_DNSSEC_BOGUS, GETDNS_DNSSEC_INDETERMINATE, and GETDNS_DNSSEC_INSECURE. Thus, a reply might look like:</p>

<pre>{     # This is the first reply
      &quot;dnssec_status&quot;: GETDNS_DNSSEC_INDETERMINATE,
      &quot;header&quot;: { &quot;id&quot;: 23456, &quot;qr&quot;: 1, &quot;opcode&quot;: 0, ... },
      . . .
</pre>

<p>If instead of returning the status, you want to only see secure results, use the dnssec_return_only_secure extension. The extension's value (an int) is set to GETDNS_EXTENSION_TRUE to cause only records that the API can validate as secure with DNSSEC to be returned in the replies_tree and replies_full lists. No additional names are added to the dict of the record; the change is that some records might not appear in the results. When this context option is set, if the API receives DNS replies but none are determined to be secure, the error code at the top level of the response object is GETDNS_RESPSTATUS_NO_SECURE_ANSWERS.</p>

<p>Applications that want to do their own validation will want to have the DNSSEC-related records for a particular response. Use the dnssec_return_validation_chain extension. The extension's value (an int) is set to GETDNS_EXTENSION_TRUE to cause a set of additional DNSSEC-related records needed for validation to be returned in the response object. This set comes as validation_chain (a list) at the top level of the response object. This list includes all resource record dicts for all the resource records (DS, DNSKEY and their RRSIGs) that are needed to perform the validation from the root up. Thus, a reply might look like:</p>

<pre>{     # This is the response object
    &quot;validation_chain&quot;:
    [ { &quot;name&quot;: &lt;bindata for .&gt;,
    &quot;type&quot;: GETDNS_RRTYPE_DNSKEY,
    &quot;rdata&quot;: { &quot;flags&quot;: 256, . . . },
      . . . 
    },
    { &quot;name&quot;: &lt;bindata for .&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_DNSKEY,
      &quot;rdata&quot;: { &quot;flags&quot;: 257, . . . },
      . . .
    },
    { &quot;name&quot;: &lt;bindata for .&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_RRSIG,
      &quot;rdata&quot;: { &quot;signers_name&quot;: &lt;bindata for .&gt;,
                 &quot;type_covered&quot;: GETDNS_RRTYPE_DNSKEY,
                 . . .
               },
    },
    { &quot;name&quot;: &lt;bindata for com.&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_DS,
      . . .
    },
    { &quot;name&quot;: &lt;bindata for com.&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_RRSIG
      &quot;rdata&quot;: { &quot;signers_name&quot;: &lt;bindata for .&gt;,
                 &quot;type_covered&quot;: GETDNS_RRTYPE_DS,
                 . . .
               },
      . . .
    },
    { &quot;name&quot;: &lt;bindata for com.&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_DNSKEY
      &quot;rdata&quot;: { &quot;flags&quot;: 256, . . . },
      . . .
    },
    { &quot;name&quot;: &lt;bindata for com.&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_DNSKEY
      &quot;rdata&quot;: { &quot;flags&quot;: 257, . . . },
      . . .
    },
    { &quot;name&quot;: &lt;bindata for com.&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_RRSIG
      &quot;rdata&quot;: { &quot;signers_name&quot;: &lt;bindata for com.&gt;,
                 &quot;type_covered&quot;: GETDNS_RRTYPE_DNSKEY,
                 . . .
               },
      . . .
    },
    { &quot;name&quot;: &lt;bindata for example.com.&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_DS,
      . . .
    },
    { &quot;name&quot;: &lt;bindata for example.com.&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_RRSIG
      &quot;rdata&quot;: { &quot;signers_name&quot;: &lt;bindata for com.&gt;,
                 &quot;type_covered&quot;: GETDNS_RRTYPE_DS,
                 . . .
               },
      . . .
    },
    { &quot;name&quot;: &lt;bindata for example.com.&gt;,
      &quot;type&quot;: GETDNS_RRTYPE_DNSKEY
      &quot;rdata&quot;: { &quot;flags&quot;: 257, ... },
      . . .
    },
    . . .
  ]
  &quot;replies_tree&quot;:
  [
  . . .
</pre>

<p>If a request is using a context in which stub resolution is set, and that request also has any of the dnssec_return_status, dnssec_return_only_secure, or dnssec_return_validation_chain extensions specified, the API will not perform the request and will instead return an error of GETDNS_RETURN_DNSSEC_WITH_STUB_DISALLOWED.</p>
 <h2>OPT RESOURCE RECORDS</h2>
<p>For lookups that need an OPT resource record in the Additional Data section, use the add_opt_parameters extension. The extension's value (a dict) contains the parameters; these are described in more detail in RFC 2671. They are:</p>

<p><i>maximum_udp_payload_size</i> (an int) between 512 and 65535; if not specified, this defaults to those from the DNS context</p>

<p><i>extended_rcode</i> (an int) between 0 and 255; if not specified, this defaults to those from the DNS context</p>

<p><i>version</i> (an int) between 0 and 255; if not specified, this defaults to 0</p>

<p><i>do_bit</i> (an int) between 0 and 1; if not specified, this defaults to those from the DNS context</p>

<p><i>options</i> (a list) contains dicts for each option to be specified. Each list time contains two names: option_code (an int) and option_data (a bindata). The API marshalls the entire set of options into a properly-formatted RDATA for the resource record.</p>

<p>It is very important to note that the OPT resource record specified in the add_opt_parameters extension might not be the same the one that the API sends in the query. For example, if the application also includes any of the DNSSEC extensions, the API will make sure that the OPT resource record sets the resource record appropriately, making the needed changes to the settings from the add_opt_parameters extension.</p>

<p>The use of this extension can conflict with the values in the DNS context. For example, the default for an OS might be a maximum payload size of 65535, but the extension might specify 1550. In such a case, the API will honor the values stated in the extension, but will honor the values from the DNS context if values are not given in the extension.</p>
 <h2>RESPONSE DATA</h2>
<p>The callback function contains a pointer to a response object. A response object is always a dict. The response object always contains at least three names: replies_full (a list) and replies_tree (a list), and status (an int). replies_full is a list of DNS replies (each is bindata) as they appear on the wire. replies_tree is a list of DNS replies (each is a dict) with the various part of the reply parsed out. status is a status code for the query.</p>

<p>Because the API might be extended in the future, a response object might also contain names other than replies_full, replies_tree, and status. Similarly, any of the dicts described here might be extended in later versions of the API. Thus, an application using the API must not assume that it knows all possible names in a dict.</p>

<p>The following lists the status codes for response objects. Note that, if the status is that there are no responses for the query, the lists in replies_full and replies_tree will have zero length.</p>

<p><b>GETDNS_RESPSTATUS_GOOD</b> At least one response was returned</p>
<p><b>GETDNS_RESPSTATUS_NO_NAME</b> Queries for the name yielded all negative responses</p>
<p><b>GETDNS_RESPSTATUS_ALL_TIMEOUT</b> All queries for the name timed out</p>
<p><b>GETDNS_RESPSTATUS_NO_SECURE_ANSWERS</b> The context setting for getting only secure responses was specified, and at least one DNS response was received, but no DNS response was determined to be secure through DNSSEC.</p>

<p>The top level of replies_tree can optionally have the following names: canonical_name (a bindata), intermediate_aliases (a list), answer_ipv4_address (a bindata), answer_ipv6_address (a bindata), and answer_type (an int).</p>

<p>The value of canonical_name is the name that the API used for its lookup. It is in FQDN presentation format. The values in the intermediate_aliases list are domain names from any CNAME or unsynthesized DNAME found when resolving the original query. The list might have zero entries if there were no CNAMEs in the path. These may be useful, for example, for name comparisons when following the rules in RFC 6125. The value of answer_ipv4_address and answer_ipv6_address are the addresses of the server from which the answer was received. The value of answer_type is the type of name service that generated the response. The values are:</p>

<p><br/> GETDNS_NAMETYPE_DNS
<br/> Normal DNS (RFC 1035)
<br/> GETDNS_NAMETYPE_WINS
<br/> The WINS name service (some reference needed)</p>

<p>If the call was getdns_address or getdns_address_sync, the top level of replies_tree has an additional name, just_address_answers (a list). The value of just_address_answers is a list that contains all of the A and AAAA records from the answer sections of any of the replies, in the order they appear in the replies. Each item in the list is a dict with at least two names: address_type (whose value is a bindata; it is currently either &quot;IPv4&quot; or &quot;IPv6&quot;) and address_data (whose value is a bindata). Note that the dnssec_return_only_secure extension affects what will appear in the just_address_answers list. If the DNS returns other address types, those types will appear in this list as well.</p>

<p>The API can make service discovery through SRV records easier. If the call was getdns_service or getdns_service_sync, the top level of replies_tree has an additional name, srv_addresses (a list). The list is ordered by priority and weight based on the weighting algorithm in RFC 2782, lowest priority value first. Each element of the list is dict has at least two names: port and domain_name. If the API was able to determine the address of the target domain name (such as from its cache or from the Additional section of responses), the dict for an element will also contain address_type (whose value is a bindata; it is currently either &quot;IPv4&quot; or &quot;IPv6&quot;) and address_data (whose value is a bindata). Note that the dnssec_return_only_secure extension affects what will appear in the srv_addresses list.</p>
 <h2>STRUCTURE OF DNS REPLIES_TREE</h2>
<p>The names in each entry in the the replies_tree list for DNS responses include header (a dict), question (a dict), answer (a list), authority (a list), and additional (a list), corresponding to the sections in the DNS message format. The answer, authority, and additional lists each contain zero or more dicts, with each dict in each list representing a resource record.</p>

<p>The names in the header dict are all the fields from Section 4.1.1. of RFC 1035. They are: id, qr, opcode, aa, tc, rd, ra, z, rcode, qdcount, ancount, nscount, and arcount. All are ints.</p>

<p>The names in the question dict are the three fields from Section 4.1.2. of RFC 1035: qname (a bindata), qtype (an int), and qclass (an int).</p>

<p>Resource records are a bit different than headers and question sections in that the RDATA portion often has its own structure. The other names in the resource record dicts are name (a bindata), type (an int), class (an int), ttl (an int) and rdata (a dict); there is no name equivalent to the RDLENGTH field.</p>

<p>The rdata dict has different names for each response type. There is a complete list of the types defined in the API. For names that end in &quot;-obsolete&quot; or &quot;-unknown&quot;, the bindata is the entire RDATA field. For example, the rdata for an A record has a name ipv4_address (a bindata); the rdata for an SRV record has the names priority (an int), weight (an int), port (an int), and target (a bindata).</p>

<p>Each rdata dict also has a rdata_raw field (a bindata). This is useful for types not defined in this version of the API. It also might be of value if a later version of the API allows for additional parsers. Thus, doing a query for types not known by the API still will return a result: an rdata with just a rdata_raw.</p>

<p>It is expected that later extensions to the API will give some DNS types different names. It is also possible that later extensions will change the names for some of the DNS types listed above.</p>
 <h2>CALLBACK FUNCTIONS</h2>
<p>A call to the async getdns functions typically returns before any network or file I/O occurs. After the API marshalls all the needed information, it calls the callback function that was passed by the application. The callback function might be called at any time, even before the calling function has returned. The API guarantees that the callback will be called exactly once unless the calling function returned an error, in which case the callback function is never called.</p>
<p>The getdns calling function calls the callback with the parameters defined as follows:</p>
<p>typedef void (*getdns_callback_t)(</p>
<p>getdns_context_t context,
<br/>
uint16_t callback_type,
<br/>
getdns_dict *response,
<br/>
void *userarg,
<br/>
getdns_transaction_t transaction_id)</p>

<p><i>context</i> see getdns_context (3)</p>

<p><i>callback_type</i> Supplies the reason for the callback.</p> <p><b>GETDNS_CALLBACK_COMPLETE</b> The response has the requested data in it</p>
<p><b>GETDNS_CALLBACK_CANCEL</b> The calling program canceled the callback; response is NULL</p>
<p><b>GETDNS_CALLBACK_TIMEOUT</b> The requested action timed out; response is NULL</p>
<p><b>GETDNS_CALLBACK_ERROR</b> The requested action had an error; response is NULL</p> 
<p><i>response</i> A response object with the response data. This is described in the section titled &quot;RESPONSE DATA&quot; elsewhere in this manual page. The response object is part of the API's memory space, and will be freed by the API with the callback returns.</p>

<p><i>userarg</i> Identical to the userarg passed to the calling function.</p>

<p><i>transaction_id</i> The transaction identified assigned by the calling function, used to associate a DNS response to a specific DNS request.</p>

<p>To cancel an outstanding callback, use the following function.</p>

<p><br/>
getdns_return_t
<br/>
<b>getdns_cancel_callback</b> (getdns_context_t context, getdns_transaction_t transaction_id)</p>

<p>This causes the API to call the callback with a callback_type of GETDNS_CALLBACK_CANCEL if the callback for this transaction_id has not already been called. The callback code for cancellation should clean up any memory related to the identified call, such as to deallocate the memory for the userarg. getdns_cancel_callback() may return immediately, even before the callback finishes its work and returns. Calling getdns_cancel_callback() with a transaction_id of a callback that has already been called or an unknown transaction_id returns GETDNS_RETURN_UNKNOWN_TRANSACTION; otherwise, getdns_cancel_callback() returns GETDNS_RETURN_GOOD.</p>
  <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>DIAGNOSTICS</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getdns_address/">getdns_address</a></b>(3), <b>getdns_bindata</b>(3), <b><a href="/docs/linux/man/3-getdns_context/">getdns_context</a></b>(3), <b><a href="/docs/linux/man/3-getdns_convert/">getdns_convert</a></b>(3), <b><a href="/docs/linux/man/3-getdns_dict/">getdns_dict</a></b>(3), <b><a href="/docs/linux/man/3-getdns_general/">getdns_general</a></b>(3), <b><a href="/docs/linux/man/3-getdns_hostname/">getdns_hostname</a></b>(3), <b><a href="/docs/linux/man/3-getdns_list/">getdns_list</a></b>(3), <b><a href="/docs/linux/man/3-getdns_root_trust_anchor/">getdns_root_trust_anchor</a></b>(3) <b><a href="/docs/linux/man/3-getdns_service/">getdns_service</a></b>(3) <b><a href="/docs/linux/man/3-getdns_validate_dnssec/">getdns_validate_dnssec</a></b>(3)</p>
 <h2>REPORTING PROBLEMS</h2>
<p>Bug reports should be sent to the getdns-bugs@getdns.net</p>
 <h2>AUTHORS</h2>
<p>The getdns API was documented by Paul Hoffman. This implementation of the getdns API was written by:</p>

<p><br/>
Craig Despeaux, Verisign Inc.
<br/>
John Dickinson, Sinodun
<br/>
Sara Dickinson, Sinodun
<br/>
Neel Goyal, Verisign Inc.
<br/>
Shumon Huque, Verisign Labs
<br/>
Olaf Kolkman, NLnet Labs
<br/>
Allison Mankin, Verisign Inc. - Verisign Labs.
<br/>
Melinda Shore, No Mountain Software LLC
<br/>
Willem Toorop, NLnet Labs
<br/>
Gowri Visweswaran, Verisign Labs
<br/>
Wouter Wijngaards, NLnet Labs
<br/>
Glen Wiley, Verisign Inc.</p>
