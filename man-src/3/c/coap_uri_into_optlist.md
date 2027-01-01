---
title: "coap_uri_into_optlist(3)"
name: "coap_uri_into_optlist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_uri_into_optlist/"
description: "coap_uri, coap_split_uri, coap_split_proxy_uri, coap_new_uri, coap_clone_uri, coap_delete_uri, coap_uri_into_optlist, coap_uri_into_options – Work with CoAP URIs"
---

<p>coap_uri, coap_split_uri, coap_split_proxy_uri, coap_new_uri, coap_clone_uri, coap_delete_uri, coap_uri_into_optlist, coap_uri_into_options – Work with CoAP URIs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
int coap_split_uri(const uint8_t *uri_def, size_t length, coap_uri_t *uri);
int coap_split_proxy_uri(const uint8_t *uri_def, size_t length, coap_uri_t *uri);
coap_uri_t *coap_new_uri(const uint8_t *uri_def, unsigned int length);
coap_uri_t *coap_clone_uri(const coap_uri_t *uri);
void coap_delete_uri(coap_uri_t *uri);
int coap_uri_into_optlist(const coap_uri_t *uri, const coap_address_t *dst, coap_optlist_t **optlist_chain, int create_port_host_opt);
int coap_uri_into_options(const coap_uri_t *uri, const coap_address_t *dst, coap_optlist_t **optlist_chain, int create_port_host_opt, uint8_t *buf, size_t buflen);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>This man page describes the functionality available to work with CoAP URIs and break them down into the component parts.</p>
<p>A CoAP URI is of the form</p>
<p>&lt;scheme&gt;&lt;host&gt;&lt;(optional):port&gt;&lt;(optional)path&gt;&lt;(optional)?query&gt;</p>
<p>where <i>scheme</i> can be one of coap://, coaps://, coap+tcp:// and coaps+tcp://.</p>
<p><i>host</i> can be an IPv4 or IPv6 (enclosed in []) address, a DNS resolvable name or a Unix domain socket name which is encoded as a unix file name with %2F replacing each / of the file name so that the start of the <i>path</i> can easily be determined.</p>
<p><i>(optional):port</i> is ignored for Unix domain socket’s <i>host</i> definitions.</p>
<p>The parsed uri structure is of the form</p>
 <pre>typedef struct {
  coap_str_const_t host;  /* The host part of the URI */
  uint16_t port;          /* The port in host byte order */
  coap_str_const_t path;  /* The complete path if present or {0, NULL}.
                             Needs to be split using coap_path_into_optlist(3)
                             or coap_uri_into_optlist(). */
  coap_str_const_t query; /* The complete query if present or {0, NULL}.
                             Needs to be split using coap_query_into_optlist(3)
                             or coap_uri_into_optlist(). */
  enum coap_uri_scheme_t scheme; /* The parsed scheme specifier. */
} coap_uri_t;</pre> <h2>FUNCTIONS</h2>
<p><b>Function: coap_split_uri()</b></p>
<p>The <b>coap_split_uri</b>() function is used to parse the provided <i>uri_def</i> of length <i>length</i> into the component parts held in the <i>uri</i> structure. These component parts are the host, port, path, query and the CoAP URI scheme.</p>
<p><b>Function: coap_split_proxy_uri()</b></p>
<p>The <b>coap_split_proxy_uri</b>() function is used to parse the provided <i>uri_def</i> of length <i>length</i> into the component parts held in the <i>uri</i> structure. These component parts are the host, port, path, query and the URI scheme. The schemes also includes support for http:// and https:// as the proxy may need to be a coap-to-http proxy.</p>
<p><b>Function: coap_new_uri()</b></p>
<p>The <b>coap_new_uri</b>() function creates a new coap_uri_t structure and populates it using <b>coap_split_uri</b>() with <i>uri_def</i> and <i>length</i> as input. The returned coap_uri_t structure needs to be freed off using <b>coap_delete_uri</b>().</p>
<p><b>Function: coap_clone_uri()</b></p>
<p>The <b>coap_clone_uri</b>() function duplicates a <i>uri</i> coap_uri_t structure. The returned coap_uri_t structure needs to be freed off using <b>coap_delete_uri</b>().</p>
<p><b>Function: coap_delete_uri()</b></p>
<p>The <b>coap_delete_uri</b>() function frees off a previously created <i>uri</i> coap_uri_t structure.</p>
<p><b>Function: coap_uri_into_optlist()</b></p>
<p>The <b>coap_uri_into_optlist</b>() function takes the <i>uri</i> structure and then takes CoAP options derived from this information and adds them to <i>optlist_chain</i>. The initial <i>optlist_chain</i> entry should be set to NULL before this function is called (unless <b>coap_insert_optlist</b>(3) has been previously used).</p>
<p>If <i>dst</i> is not NULL and <i>create_port_host_opt</i> is not 0, then the Uri-Host option is added in if the <i>uri</i> host definition is not an exact match with the ascii readable version of _dst.</p>
<p>If the port is not the default port and <i>create_port_host_opt</i> is not 0, then the Uri-Port option is added to <i>optlist_chain</i>.</p>
<p>If there is a path, then this is broken down into individual Uri-Path options for each segment which are then added to <i>optlist_chain</i>.</p>
<p>Likewise, if there is a query, individual Uri-Query options for each segment are then added to <i>optlist_chain</i>.</p>
<p><b>NOTE:</b> It is the responsibility of the application to free off the entries added to <i>optlist_chain</i> using <b>coap_delete_optlist</b>(3).</p>
<p><b>Function: coap_uri_into_options()</b></p>
<p>The <b>coap_uri_into_options</b>() function has the same functionality as <b>coap_uri_into_optlist</b>() except that <i>buf</i> and <i>buflen</i> are ignored, but the return values are different.</p> <h2>RETURN VALUES</h2>
<p><b>coap_split_uri</b>(), <b>coap_split_proxy_uri</b>(), and <b>coap_uri_into_options</b>() return 0 on success, else &lt; 0 on failure.</p>
<p><b>coap_uri_into_optlist</b>() returns 1 on success, 0 on failure.</p>
<p><b>coap_new_uri</b>() and <b>coap_clone_uri</b>() return a newly allocated coap_uri_t structure or NULL on failure.</p> <h2>EXAMPLES</h2>
<p><b>Setup PDU and Transmit</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
/*
 * Returns 0 failure, 1 success
 */
static int
parse_and_send_uri(coap_session_t *session, const char *do_uri) {
  coap_uri_t uri;
  coap_optlist_t *optlist = NULL;
  coap_pdu_t *pdu;
  coap_proto_t proto = coap_session_get_proto(session);
  const coap_address_t *dst = coap_session_get_addr_remote(session);
  int res;
  coap_mid_t mid;
  /* Parse the URI */
  res = coap_split_uri((const uint8_t *)do_uri, strlen(do_uri), &amp;uri);
  if (res != 0)
    return 0;
  /* Check the scheme matches the session type */
  switch (uri.scheme) {
  case COAP_URI_SCHEME_COAP:
    if (proto != COAP_PROTO_UDP)
      return 0;
    break;
  case COAP_URI_SCHEME_COAPS:
    if (proto != COAP_PROTO_DTLS)
      return 0;
    break;
  case COAP_URI_SCHEME_COAP_TCP:
    if (proto != COAP_PROTO_TCP)
      return 0;
    break;
  case COAP_URI_SCHEME_COAPS_TCP:
    if (proto != COAP_PROTO_TLS)
      return 0;
    break;
  case COAP_URI_SCHEME_COAP_WS:
    if (proto != COAP_PROTO_WS)
      return 0;
    break;
  case COAP_URI_SCHEME_COAPS_WS:
    if (proto != COAP_PROTO_WSS)
      return 0;
    break;
  /* Proxy support only */
  case COAP_URI_SCHEME_HTTP:
  case COAP_URI_SCHEME_HTTPS:
  case COAP_URI_SCHEME_LAST:
  default:
    return 0;
  }
  /* construct CoAP message */
  pdu = coap_pdu_init(COAP_MESSAGE_CON,
                      COAP_REQUEST_CODE_GET,
                      coap_new_message_id(session),
                      coap_session_max_pdu_size(session));
  if (pdu == NULL)
    return 0;
  /* Create all the necessary options from the URI */
  if (!coap_uri_into_optlist(&amp;uri, dst, &amp;optlist, 1))
    return 0;
  /* Add option list (which will get sorted) to the PDU */
  if (optlist) {
    res = coap_add_optlist_pdu(pdu, &amp;optlist);
    coap_delete_optlist(optlist);
    if (res != 1)
      return 0;
  }
  /* and send the PDU */
  mid = coap_send(session, pdu);
  if (mid == COAP_INVALID_MID)
    return 0;
  return 1;
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_endpoint_client</b>(3) and <b>coap_pdu_setup</b>(3).</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
