---
title: "coap_resource_release_userdata_handler(3)"
name: "coap_resource_release_userdata_handler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_resource_release_userdata_handler/"
description: "coap_resource_release_userdata_handler – Work with CoAP resources"
---

<p>coap_resource, coap_resource_init, coap_resource_unknown_init, coap_resource_unknown_init2, coap_resource_proxy_uri_init, coap_resource_proxy_uri_init2, coap_resource_reverse_proxy_init, coap_add_resource, coap_delete_resource, coap_resource_set_mode, coap_resource_set_userdata, coap_resource_get_userdata, coap_resource_release_userdata_handler, coap_resource_get_uri_path, coap_get_resource_from_uri_path, coap_print_wellknown - Work with CoAP resources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_resource_t *coap_resource_init(coap_str_const_t *uri_path, int flags);
coap_resource_t *coap_resource_unknown_init(coap_method_handler_t put_handler);
coap_resource_t *coap_resource_unknown_init2(coap_method_handler_t put_handler, int flags);
coap_resource_t *coap_resource_proxy_uri_init(coap_method_handler_t proxy_handler, size_t host_name_count, const char *host_name_list[]);
coap_resource_t *coap_resource_proxy_uri_init2(coap_method_handler_t proxy_handler, size_t host_name_count, const char *host_name_list[], int flags);
coap_resource_t *coap_resource_reverse_proxy_init(coap_method_handler_t rev_proxy_handler, int flags);
void coap_add_resource(coap_context_t *context, coap_resource_t *resource);
int coap_delete_resource(coap_context_t *context, coap_resource_t *resource);
void coap_resource_set_mode(coap_resource_t *resource, int mode);
void coap_resource_set_userdata(coap_resource_t *resource, void *data);
void *coap_resource_get_userdata(coap_resource_t *resource);
void coap_resource_release_userdata_handler(coap_context_t *context, coap_resource_release_userdata_handler_t callback);
coap_str_const_t *coap_resource_get_uri_path(coap_resource_t *resource);
coap_resource_t *coap_get_resource_from_uri_path(coap_context_t *context, coap_str_const_t *uri_path);
coap_print_status_t coap_print_wellknown(coap_context_t *context, unsigned char *buf, size_t *buflen, size_t offset, const coap_string_t *query_filter);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>CoAP Resources on a CoAP Server need to be created, updated and deleted as appropriate. The URI in the request packet defines the resource to work with, with possibly the Query or data in the request referring to a sub-resource.</p>
<p>When resources are configured on the CoAP server, the URI to match against in the request packet is specified.</p>
<p>Callback Handlers are then added to the resource to handle the different request methods. See <b>coap_register_request_handler</b>(3) for further information.</p>
<p>Adding Attributes allows textual information to be added to the resource which can then be reported back to any client doing a &quot;GET .well-known/core&quot; request. See <b>coap_add_attr</b>(3) for further information.</p>
<p>If an incoming packet request matches a resource’s URI and Method, then the appropriate callback resource handler is invoked to process the packet which should then update a suitable response packet for returning back to the requester.</p>
<p>There is support for handling incoming packets where the URI is unknown (no specific resource has been created). This could, for example, happen when a PUT request is trying to create a new resource. It is the responsibility of the unknown resource callback handler to either create a new resource for the URI or just manage things separately.</p>
<p>CoAP Observe (RFC7641) is not supported for unknown resources, so a new resource with GET handler must be created by the unknown resource callback handle matching the URI which then can be Observable.</p>
<p>There is support for handling incoming proxy based requests using the Proxy-Uri or Proxy-Scheme options.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_resource_init()</b></p>
<p>The <b>coap_resource_init</b>() function returns a newly created <i>resource</i> of type <i>coap_resource_t</i> * . <i>uri_path</i> specifies the uri string path to match against. Normally there is no need for the leading <i>/</i> - e.g. just &quot;full/path/for/resource&quot;. <i>flags</i> can be zero or more of the following definitions or’ed together.</p>
<table> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_NOTIFY_NON</b></td> <td style="vertical-align: top;">Set the notification message type to non-confirmable for any trigggered &quot;observe&quot; responses with type set to confirmable every 5 packets as required by &quot;RFC7641 4.5. Transmission&quot;. See <b>coap_observe</b>(3). <b>NOTE:</b> This flag is ignored if COAP_RESOURCE_FLAGS_NOTIFY_CON is set.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_NOTIFY_NON_ALWAYS</b></td> <td style="vertical-align: top;">Set the notification message type to always non-confirmable for any trigggered &quot;observe&quot; responses. This should only be used if a upper layer protocol requires it. See <b>coap_observe</b>(3). <b>NOTE:</b> This flag is ignored if COAP_RESOURCE_FLAGS_NOTIFY_CON is set.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_NOTIFY_CON</b></td> <td style="vertical-align: top;">Set the notification message type to confirmable for any trigggered &quot;observe&quot; responses. See <b>coap_observe</b>(3). <b>NOTE:</b> COAP_RESOURCE_FLAGS_NOTIFY_NON is assumed if COAP_RESOURCE_FLAGS_NOTIFY_CON is not set.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_RELEASE_URI</b></td> <td style="vertical-align: top;">Free off the coap_str_const_t for <i>uri_path</i> when the <i>resource</i> is deleted.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_FORCE_SINGLE_BODY</b></td> <td style="vertical-align: top;">Force all large traffic to this resource to be presented as a single body to the request handler.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_OSCORE_ONLY</b></td> <td style="vertical-align: top;">Define this resource as an OSCORE enabled access only.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_HANDLE_WELLKNOWN_CORE</b></td> <td style="vertical-align: top;">Define this when invoking <b>coap_resource_unknown_init2</b>() if .well-known/core is to be passed to the unknown URI handler rather than processed locally. Used for easily passing on a request as a reverse-proxy request.</td> </tr>
</table>

<p><b>NOTE:</b> The following flags are only tested against if <b>coap_mcast_per_resource</b>() has been called. If <b>coap_mcast_per_resource</b>() has not been called, then all resources have multicast support, libcoap adds in random delays to the responses, and 4.xx / 5.xx responses are dropped.</p>
<p><b>NOTE:</b> The pseudo resource for &quot;.well-known/core&quot; always has multicast support enabled and is not configurable. It is possible for a server to create a resource for &quot;.well-known/core&quot; that can then control the multicast support and the provided GET request handler can call <b>coap_print_wellknown</b>() to produce the same information as the pseudo resource.</p>
<table> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_HAS_MCAST_SUPPORT</b></td> <td style="vertical-align: top;">This resource has support for multicast requests.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_LIB_DIS_MCAST_DELAYS</b></td> <td style="vertical-align: top;">Disable libcoap library from adding in delays to multicast requests before sending the response back to the client. It is then the responsibility of the app to delay the responses for multicast requests. See &quot;RFC7252 8.2. Request/Response Layer&quot;. However, the pseudo resource for &quot;.well-known/core&quot; always has multicast support enabled.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_LIB_ENA_MCAST_SUPPRESS_2_05</b></td> <td style="vertical-align: top;">Enable libcoap library suppression of 205 multicast responses that are empty (overridden by RFC7967 No-Response option) for multicast requests.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_LIB_ENA_MCAST_SUPPRESS_2_XX</b></td> <td style="vertical-align: top;">Enable libcoap library suppressing 2.xx multicast responses (overridden by RFC7967 No-Response option) for multicast requests.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_LIB_DIS_MCAST_SUPPRESS_4_XX</b></td> <td style="vertical-align: top;">Disable libcoap library suppressing 4.xx multicast responses (overridden by RFC7967 No-Response option) for multicast requests.</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_RESOURCE_FLAGS_LIB_DIS_MCAST_SUPPRESS_5_XX</b></td> <td style="vertical-align: top;">Disable libcoap library suppressing 5.xx multicast responses (overridden by RFC7967 No-Response option) for multicast requests.</td> </tr>
</table>

<p><b>NOTE:</b> <i>uri_path</i>, if not 7 bit readable ASCII, binary bytes must be hex encoded according to the rules defined in &quot;RFC3986 2.1. Percent-Encoding&quot;.</p>
<p><b>Function: coap_resource_unknown_init()</b></p>
<p>The <b>coap_resource_unknown_init</b>() function returns a newly created <i>resource</i> of type <i>coap_resource_t</i> *. <i>put_handler</i> is automatically added to the <i>resource</i> to handle PUT requests to resources that are unknown. Additional handlers can be added to this resource if required.</p>
<p><b>Function: coap_resource_unknown_init2()</b></p>
<p>The <b>coap_resource_unknown_init2</b>() function returns a newly created <i>resource</i> of type <i>coap_resource_t</i> *. <i>put_handler</i> is automatically added to the <i>resource</i> to handle PUT requests to resources that are unknown. Additional handlers can be added to this resource if required. <i>flags</i> can be zero or more of the COAP_RESOURCE_FLAGS MCAST definitions.</p>
<p><b>NOTE:</b> There can only be one reverse-proxy or unknown resource handler per context - attaching a new one overrides the previous definition.</p>
<p><b>Function: coap_resource_proxy_uri_init()</b></p>
<p>The <b>coap_resource_proxy_uri_init</b>() function returns a newly created <i>resource</i> of type <i>coap_resource_t</i> *. <i>proxy_handler</i> is automatically added to the <i>resource</i> to handle PUT/POST/GET etc. requests that use the Proxy-Uri option. There is no need to add explicit request type handlers. One or more names by which the proxy is known by (IP address, DNS name etc.) must be supplied in the array defined by <i>host_name_list</i>[] which has a count of <i>host_name_count</i>. This is used to check whether the current endpoint is the proxy target address, or the request has to be passed on to an upstream server.</p>
<p><b>Function: coap_resource_proxy_uri_init2()</b></p>
<p>The <b>coap_resource_proxy_uri_init2</b>() function returns a newly created <i>resource</i> of type <i>coap_resource_t</i> *. <i>proxy_handler</i> is automatically added to the <i>resource</i> to handle PUT/POST/GET etc. requests that use the Proxy-Uri option. There is no need to add explicit request type handlers. One or more names by which the proxy is known by (IP address, DNS name etc.) must be supplied in the array defined by <i>host_name_list</i>[] which has a count of <i>host_name_count</i>. This is used to check whether the current endpoint is the proxy target address, or the request has to be passed on to an upstream server. <i>flags</i> can be zero or more COAP_RESOURCE_FLAGS MCAST definitions.</p>
<p><b>NOTE:</b> There can only be one proxy resource handler per context - attaching a new one overrides the previous definition.</p>
<p><b>Function: coap_resource_reverse_proxy_init()</b></p>
<p>The <b>coap_resource_reverse_proxy_init</b>() function returns a newly created <i>resource</i> of type <i>coap_resource_t</i> *. <i>rev_proxy_handler</i> is automatically added to the <i>resource</i> to handle all the PUT/POST/GET etc. requests including .well-known/core. There is no need to add explicit request type handlers. <i>flags</i> can be zero or more COAP_RESOURCE_FLAGS MCAST definitions.</p>
<p><b>NOTE:</b> There can only be one reverse-proxy or unknown resource handler per context - attaching a new one overrides the previous definition.</p>
<p><b>Function: coap_add_resource()</b></p>
<p>The <b>coap_add_resource</b>() function registers the given <i>resource</i> with the <i>context</i>. The <i>resource</i> must have been created by <b>coap_resource_init</b>(), <b>coap_resource_unknown_init</b>(), <b>coap_resource_unknown_init2</b>(), <b>coap_resource_proxy_uri_init</b>() or <b>coap_resource_proxy_uri_init2</b>(). The storage allocated for the <i>resource</i> will be released by <b>coap_delete_resource</b>().</p>
<p>As the <i>uri_path</i> of the resource has to be unique across all of the resources associated with a <i>context</i>, <b>coap_add_resource</b>() will delete any previous <i>resource</i> with the same <i>uri_path</i> before adding in the new <i>resource</i>.</p>
<p><b>Function: coap_delete_resource()</b></p>
<p>The <b>coap_delete_resource</b>() function deletes the resource identified by <i>resource</i>. The <i>context</i> parameter is ignored. The storage allocated for that <i>resource</i> is freed, along with any attributes associated with the <i>resource</i>.</p>
<p><b>Function: coap_resource_set_mode()</b></p>
<p>The <b>coap_resource_set_mode</b>() changes the unsolicited notification message type of <i>resource</i> to the given <i>mode</i> which must be one of COAP_RESOURCE_FLAGS_NOTIFY_NON, COAP_RESOURCE_FLAGS_NOTIFY_NON_ALWAYS or COAP_RESOURCE_FLAGS_NOTIFY_CON.</p>
<p><b>Function: coap_resource_set_userdata()</b></p>
<p>The <b>coap_resource_set_userdata</b>() function allows a pointer to user <i>data</i> to be associated with a <i>resource</i> that can accessed in any callback that includes <i>resource</i> as a parameter.</p>
<p><b>NOTE:</b> <i>data</i> must point to a static, or allocated, block of memory.</p>
<p><b>Function: coap_resource_get_userdata()</b></p>
<p>The <b>coap_resource_get_userdata</b>() function obtains the user data pointer from the <i>resource</i> that had previously been set up by <b>coap_resource_set_userdata</b>().</p>
<p><b>Function: coap_resource_release_userdata_handler()</b></p>
<p>The <b>coap_resource_release_userdata_handler</b>() function defines the <i>context</i> wide <i>callback</i> handler to call to release the allocated user data that has been added to the resource using <b>coap_resource_set_userdata</b>() when the resource is deleted. <i>callback</i> can be NULL (which is the default) if nothing needs to be freed off.</p>
<p><b>Function: coap_resource_get_uri_path()</b></p>
<p>The <b>coap_resource_get_uri_path</b>() function is used to obtain the UriPath of the <i>resource</i> definion.</p>
<p><b>Function: coap_get_resource_from_uri_path()</b></p>
<p>The <b>coap_get_resource_from_uri_path</b>() function is used to return the resource identified by the unique string <i>uri_path</i> associated with <i>context</i>.</p>
<p><b>Function: coap_print_wellknown()</b></p>
<p>The <b>coap_print_wellknown</b>() function prints the names of all known resources of the given <i>context</i> into <i>buf</i> which has a maximum size of <i>buflen</i>. The first <i>offset</i> bytes are skipped from the output to handle block transfers. Setting <i>offset</i> to 0 means the entire (matching) information is output. Setting <i>offset</i> to UINT_MAX skips, but calculates the size of, the (matching) output. The <i>query_filter</i> is usually defined by the CoAP Uri-Query options as a query.</p> <h2>RETURN VALUES</h2>
<p><b>coap_resource_init</b>(), <b>coap_resource_unknown_init</b>(), <b>coap_resource_unknown_init2</b>(), <b>coap_resource_proxy_uri_init</b>(), <b>coap_resource_proxy_uri_init2</b>() and <b>coap_resource_reverse_proxy_init</b>() return a newly created resource or NULL if there is a malloc failure.</p>
<p><b>coap_delete_resource</b>() returns 0 on failure (<i>resource</i> not found), 1 on success.</p>
<p><b>coap_resource_get_userdata</b>() returns the value previously set by the <b>coap_resource_set_userdata</b>() function or NULL.</p>
<p><b>coap_resource_get_uri_path</b>() returns the uri_path or NULL if there was a failure.</p>
<p><b>coap_get_resource_from_uri_path</b>() returns the resource or NULL if not found.</p>
<p><b>coap_print_wellknown</b>() returns COAP_PRINT_STATUS_ERROR on error. Otherwise, the lower 28 bits are set to the number of bytes that have actually been written. COAP_PRINT_STATUS_TRUNC is set when the output has been truncated.</p> <h2>EXAMPLES</h2>
<p><b>Fixed Resources Set Up</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#define INDEX &quot;This is an example server using libcoap\n&quot;
static void
hnd_get_index(coap_resource_t *resource, coap_session_t *session,
              const coap_pdu_t *request, const coap_string_t *query,
              coap_pdu_t *response) {
  unsigned char buf[3];
  /* Remove (void) definition if variable is used */
  (void)resource;
  (void)session;
  (void)request;
  (void)query;
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_CONTENT);
  coap_add_option(response,
                  COAP_OPTION_CONTENT_TYPE,
                  coap_encode_var_safe(buf, sizeof(buf),
                                       COAP_MEDIATYPE_TEXT_PLAIN),
                  buf);
  coap_add_option(response,
                  COAP_OPTION_MAXAGE,
                  coap_encode_var_safe(buf, sizeof(buf), 0x2ffff), buf);
  coap_add_data(response, strlen(INDEX), (const uint8_t *)INDEX);
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_CONTENT);
}
static void
hnd_delete_time(coap_resource_t *resource, coap_session_t *session,
                const coap_pdu_t *request, const coap_string_t *query,
                coap_pdu_t *response) {
  /* Remove (void) definition if variable is used */
  (void)resource;
  (void)session;
  (void)request;
  (void)query;
  /* .. code .. */
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_DELETED);
}
static void
hnd_get_time(coap_resource_t *resource, coap_session_t *session,
             const coap_pdu_t *request, const coap_string_t *query,
             coap_pdu_t *response) {
  /* Remove (void) definition if variable is used */
  (void)resource;
  (void)session;
  (void)request;
  (void)query;
  (void)response;
  /* .. code .. */
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_CONTENT);
}
static void
hnd_put_time(coap_resource_t *resource, coap_session_t *session,
             const coap_pdu_t *request, const coap_string_t *query,
             coap_pdu_t *response) {
  /* Remove (void) definition if variable is used */
  (void)resource;
  (void)session;
  (void)request;
  (void)query;
  (void)response;
  /* .. code .. */
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_CHANGED);
}
static void
init_resources(coap_context_t *ctx) {
  coap_resource_t *r;
  /* Create a resource to return general information */
  r = coap_resource_init(NULL, 0);
  coap_register_request_handler(r, COAP_REQUEST_GET, hnd_get_index);
  /* Document resource for '.well-known/core' request */
  coap_add_attr(r, coap_make_str_const(&quot;ct&quot;), coap_make_str_const(&quot;0&quot;), 0);
  coap_add_attr(r, coap_make_str_const(&quot;title&quot;),
                coap_make_str_const(&quot;\&quot;General Info\&quot;&quot;), 0);
  coap_add_resource(ctx, r);
  /* Create a resource to return return or update time */
  r = coap_resource_init(coap_make_str_const(&quot;time&quot;),
                         COAP_RESOURCE_FLAGS_NOTIFY_CON);
  coap_resource_set_get_observable(r, 1);
  coap_register_request_handler(r, COAP_REQUEST_GET, hnd_get_time);
  coap_register_request_handler(r, COAP_REQUEST_PUT, hnd_put_time);
  coap_register_request_handler(r, COAP_REQUEST_DELETE, hnd_delete_time);
  /* Document resource for 'time' request */
  coap_add_attr(r, coap_make_str_const(&quot;ct&quot;), coap_make_str_const(&quot;0&quot;), 0);
  coap_add_attr(r, coap_make_str_const(&quot;title&quot;),
                coap_make_str_const(&quot;\&quot;Internal Clock\&quot;&quot;), 0);
  coap_add_attr(r, coap_make_str_const(&quot;rt&quot;), coap_make_str_const(&quot;\&quot;secs\&quot;&quot;),
                0);
  coap_add_attr(r, coap_make_str_const(&quot;if&quot;), coap_make_str_const(&quot;\&quot;clock\&quot;&quot;),
                0);
  coap_add_resource(ctx, r);
}</pre> <p><b>Dynamic Resources Set Up</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
/* Regular DELETE handler - used by resources created by the
 * Unknown Resource PUT handler */
static void
hnd_delete(coap_resource_t *resource, coap_session_t *session,
           const coap_pdu_t *request, const coap_string_t *query,
           coap_pdu_t *response) {
  /* Remove (void) definition if variable is used */
  (void)session;
  (void)request;
  (void)query;
  (void)response;
  /* .. code .. */
  /* Dynamic resource no longer required - delete it */
  coap_delete_resource(NULL, resource);
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_DELETED);
}
/* Regular GET handler - used by resources created by the
 * Unknown Resource PUT handler */
static void
hnd_get(coap_resource_t *resource, coap_session_t *session,
        const coap_pdu_t *request, const coap_string_t *query,
        coap_pdu_t *response) {
  coap_str_const_t *get_uri_path;
  /* Remove (void) definition if variable is used */
  (void)resource;
  (void)session;
  (void)request;
  (void)query;
  /*
   * Get the specific resource being requested to determine what the response is
   * The uri_path string is a const pointer
   */
  get_uri_path = coap_resource_get_uri_path(resource);
  /* .. code .. */
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_CONTENT);
}
/* Regular PUT handler - used by resources created by the
 * Unknown Resource PUT handler */
static void
hnd_put(coap_resource_t *resource, coap_session_t *session,
        const coap_pdu_t *request, const coap_string_t *query,
        coap_pdu_t *response) {
  /* Remove (void) definition if variable is used */
  (void)resource;
  (void)session;
  (void)query;
  coap_string_t *put_uri_path;
  size_t length;
  const uint8_t *data;
  size_t offset;
  size_t total;
  int new_resource = 0;
  /* get the uri_path */
  put_uri_path = coap_get_uri_path(request);
  if (!put_uri_path) {
    coap_pdu_set_code(response, COAP_RESPONSE_CODE_NOT_FOUND);
    return;
  }
  coap_get_data_large(request, &amp;length, &amp;data, &amp;offset, &amp;total);
  /* .. code .. */
  /* Need to do this as coap_get_uri_path() created it */
  coap_delete_string(put_uri_path);
  if (length + offset &lt; total)
    coap_pdu_set_code(response, COAP_RESPONSE_CODE_CONTINUE);
  else if (new_resource)
    coap_pdu_set_code(response, COAP_RESPONSE_CODE_CREATED);
  else
    coap_pdu_set_code(response, COAP_RESPONSE_CODE_CHANGED);
}
static int
check_url_fn(coap_string_t *uri_path, uint8_t code) {
  /* Remove (void) definition if variable is used */
  (void)uri_path;
  (void)code;
  /* Code to determine whether the uri is valid or not */
  return 1;
}
/* Unknown Resource PUT handler */
static void
hnd_put_unknown(coap_resource_t *resource, coap_session_t *session,
                const coap_pdu_t *request, const coap_string_t *query,
                coap_pdu_t *response) {
  /* Remove (void) definition if variable is used */
  (void)resource;
  coap_pdu_code_t req_code = coap_pdu_get_code(request);
  coap_resource_t *r;
  coap_string_t *uri_path;
  /* get the uri_path - which will get used by coap_resource_init() */
  uri_path = coap_get_uri_path(request);
  if (!uri_path) {
    coap_pdu_set_code(response, COAP_RESPONSE_CODE_NOT_FOUND);
    return;
  }
  /* Check if new URI Path is valid */
  if (!check_url_fn(uri_path, req_code)) {
    coap_pdu_set_code(response, COAP_RESPONSE_CODE_NOT_FOUND);
    coap_delete_string(uri_path);
    return;
  }
  /*
   * Create a resource to handle the new URI
   * uri_path will get deleted when the resource is removed
   */
  r = coap_resource_init((coap_str_const_t *)uri_path,
                         COAP_RESOURCE_FLAGS_RELEASE_URI | COAP_RESOURCE_FLAGS_NOTIFY_NON);
  coap_register_request_handler(r, COAP_REQUEST_PUT, hnd_put);
  coap_register_request_handler(r, COAP_REQUEST_DELETE, hnd_delete);
  /* We possibly want to Observe the GETs */
  coap_resource_set_get_observable(r, 1);
  coap_register_request_handler(r, COAP_REQUEST_GET, hnd_get);
  coap_add_resource(coap_session_get_context(session), r);
  /* Do the PUT for this first call */
  hnd_put(r, session, request, query, response);
  return;
}
/* Initialize single Unknown Resource PUT handler */
static void
init_resources(coap_context_t *ctx) {
  coap_resource_t *r;
  /* Create a resource to handle PUTs to unknown URIs */
  r = coap_resource_unknown_init2(hnd_put_unknown, 0);
  /*
   * Additional handlers can be added - for example
   *  coap_register_request_handler(r, COAP_REQUEST_POST, hnd_post_unknown);
   *  coap_register_request_handler(r, COAP_REQUEST_GET, hnd_get_unknown);
   *  coap_register_request_handler(r, COAP_REQUEST_DELETE, hnd_delete_unknown);
   */
  coap_add_resource(ctx, r);
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_attribute</b>(3), <b>coap_context</b>(3), <b>coap_handler</b>(3) and <b>coap_observe</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC3986: Uniform Resource Identifier (URI): Generic Syntax&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
