---
title: "coap_verify_proxy_scheme_supported(3)"
name: "coap_verify_proxy_scheme_supported"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_verify_proxy_scheme_supported/"
description: "coap_proxy, coap_proxy_forward_request, coap_proxy_forward_response, coap_verify_proxy_scheme_supported – Work with CoAP proxies"
---

<p>coap_proxy, coap_proxy_forward_request, coap_proxy_forward_response, coap_verify_proxy_scheme_supported – Work with CoAP proxies</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
int coap_proxy_forward_request(coap_session_t *session, const coap_pdu_t *request, coap_pdu_t *response, coap_resource_t *resource, coap_cache_key_t *cache_key, coap_proxy_server_list_t *server_list);
coap_response_t coap_proxy_forward_response(coap_session_t *session, const coap_pdu_t *received_, coap_cache_key_t **cache_key);
int coap_verify_proxy_scheme_supported(coap_uri_scheme_t scheme);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>To simplify some of the CoAP proxy requirements, some of the proxy forwarding functionality is provided by libcoap.</p>
<p>The resourse handlers to handle forward or reverse proxy requests are defined using <b>coap_resource_proxy_uri_init2</b>(3) or coap_resource_reverse_proxy_init*(3).</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_proxy_forward_request()</b></p>
<p>The <b>coap_proxy_forward_request</b>() function is called from a request handler when the request needs to be forwarded to an upstream server with a possible change in protocol.</p>
<p><b>Function: coap_proxy_forward_response()</b></p>
<p>The <b>coap_proxy_forward_response</b>() function is used to cleanup / free any information set up by the <b>coap_startup</b>() function and should be the last <b>coap_</b>*() function called. The only safe function that can be called after <b>coap_cleanup</b>() is <b>coap_startup</b>() to re-initialize the libcoap logic.</p>
<p><b>NOTE:</b> Calling <b>coap_cleanup</b>() in one thread while continuing to use other <b>coap_</b>*() function calls in a different thread is not supported - even if they are using a different coap_context_t.</p>
<p><b>NOTE:</b> All other libcoap cleanups should called prior to <b>coap_cleanup</b>(), e.g. <b>coap_free_context</b>(3).</p>
<p><b>Function: coap_verify_proxy_scheme_supported()</b></p>
<p>The <b>coap_proxy_forward_request</b>() function is called from a request handler when the request needs to be forwarded to an upstream server with a possible change in protocol.</p> <h2>RETURN VALUES</h2>
<p><b>coap_proxy_forward_request</b>() and <b>coap_verify_proxy_scheme_supported</b>() return 1 on success and 0 on failure.</p>
<p><b>coap_proxy_forward_response</b>() returns one of COAP_RESPONSE_OK or COAP_RESPONSE_FAIL.</p> <h2>EXAMPLES</h2>
<p><b>Forward Proxy Set Up</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
static size_t proxy_host_name_count = 0;
static const char **proxy_host_name_list = NULL;
static coap_proxy_server_list_t forward_proxy = { NULL, 0, 0, COAP_PROXY_FORWARD, 0, 300};
static void
hnd_forward_proxy_uri(coap_resource_t *resource,
                      coap_session_t *session,
                      const coap_pdu_t *request,
                      const coap_string_t *query COAP_UNUSED,
                      coap_pdu_t *response) {
  if (!coap_proxy_forward_request(session, request, response, resource,
                                  NULL, &amp;forward_proxy)) {
    coap_log_debug(&quot;hnd_forward_proxy_uri: Failed to forward PDU\n&quot;);
    /* Non ACK response code set on error detection */
  }
  /* Leave response code as is */
}
static coap_response_t
proxy_response_handler(coap_session_t *session,
                       const coap_pdu_t *sent COAP_UNUSED,
                       const coap_pdu_t *received,
                       const coap_mid_t id COAP_UNUSED) {
  return coap_proxy_forward_response(session, received, NULL);
}
static void
init_resources(coap_context_t *ctx) {
  coap_resource_t *r;
  /* See coap_resource_proxy_uri_init2(3) */
  r = coap_resource_proxy_uri_init2(hnd_forward_proxy_uri, proxy_host_name_count,
                                    proxy_host_name_list, 0);
  coap_add_resource(ctx, r);
  coap_register_response_handler(ctx, proxy_response_handler);
  /* Add in event or nack handlers if required */
}
static void
init_proxy_info(coap_uri_t *proxy_uri, const char *proxy_host_name) {
  coap_proxy_server_t *new_entry;
  new_entry = realloc(forward_proxy.entry,
                      (forward_proxy.entry_count + 1)*sizeof(forward_proxy.entry[0]));
  if (!new_entry) {
    coap_log_err(&quot;CoAP Proxy realloc() error\n&quot;);
    return;
  }
  /* Can have multiple of these upstream proxy hosts for doing round robin etc. */
  forward_proxy.entry = new_entry;
  memset(&amp;forward_proxy.entry[forward_proxy.entry_count], 0, sizeof(forward_proxy.entry[0]));
  forward_proxy.entry[forward_proxy.entry_count].uri = *proxy_uri;
  forward_proxy.entry_count++;
  /* The proxy host could be known by multile names - add them all in */
  proxy_host_name_count = 0;
  proxy_host_name_list = coap_malloc(proxy_host_name_count * sizeof(char *));
  proxy_host_name_list[0] = proxy_host_name;
}</pre> <p><b>Reverse Proxy Set Up</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
static coap_proxy_server_list_t reverse_proxy = { NULL, 0, 0, COAP_PROXY_REVERSE_STRIP, 0, 10};
static void
hnd_reverse_proxy_uri(coap_resource_t *resource,
                      coap_session_t *session,
                      const coap_pdu_t *request,
                      const coap_string_t *query COAP_UNUSED,
                      coap_pdu_t *response) {
  if (!coap_proxy_forward_request(session, request, response, resource,
                                  NULL, &amp;reverse_proxy)) {
    coap_log_debug(&quot;hnd_reverse_proxy: Failed to forward PDU\n&quot;);
    /* Non ACK response code set on error detection */
  }
  /* Leave response code as is */
}
static coap_response_t
proxy_response_handler(coap_session_t *session,
                       const coap_pdu_t *sent COAP_UNUSED,
                       const coap_pdu_t *received,
                       const coap_mid_t id COAP_UNUSED) {
  return coap_proxy_forward_response(session, received, NULL);
}
static void
init_resources(coap_context_t *ctx) {
  coap_resource_t *r;
  /* See coap_resource_reverse_proxy_init(3) */
  r = coap_resource_reverse_proxy_init(hnd_reverse_proxy_uri, 0);
  coap_add_resource(ctx, r);
  coap_register_response_handler(ctx, proxy_response_handler);
  /* Add in event or nack handlers if required */
}</pre> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
