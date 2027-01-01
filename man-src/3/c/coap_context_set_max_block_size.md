---
title: "coap_context_set_max_block_size(3)"
name: "coap_context_set_max_block_size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_context_set_max_block_size/"
description: "coap_context_set_max_block_size – Work with CoAP Blocks"
---

<p>coap_block, coap_context_set_block_mode, coap_context_set_max_block_size, coap_add_data_large_request, coap_add_data_large_response, coap_get_data_large, coap_block_build_body, coap_q_block_is_supported - Work with CoAP Blocks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
void coap_context_set_block_mode(coap_context_t *context, uint32_t block_mode);
int coap_context_set_max_block_size(coap_context_t *context, size_t max_block_size);
int coap_add_data_large_request(coap_session_t *session, coap_pdu_t *pdu, size_t length, const uint8_t *data, coap_release_large_data_t release_func, void *app_ptr);
int coap_add_data_large_response(coap_resource_t *resource, coap_session_t *session, const coap_pdu_t *request, coap_pdu_t *response, const coap_string_t *query, uint16_t media_type, int maxage, uint64_t etag, size_t length, const uint8_t *data, coap_release_large_data_t release_func, void *app_ptr);
int coap_get_data_large(const coap_pdu_t *pdu, size_t *length, const uint8_t **_data, size_t *offset, size_t *total);
coap_binary_t *coap_block_build_body(coap_binary_t *body_data, size_t length, const uint8_t *data, size_t offset, size_t total);
int coap_q_block_is_supported(void);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>Regular setting up of a PDU and transmission is covered in <b>coap_pdu_setup</b>(3) where all the payload data can fit in a single packet. This man page covers how to work with PDUs where the overall body of information may need to be split across several packets by using CoAP Block-Wise Transfers (RFC7959 and RFC9177).</p>
<p>The block-wise transfers can be controlled by the application, or libcoap is instructed to do all the requests for the next blocks and only present the final body of the result to the application. In summary, the following three ways handle processing a body of data that has to be split across multiple payloads (blocks).</p>

<p>1.Application does all the work</p><p>It is the responsibility of the application to analyze each block transmission at receipt and then generate the next request as per RFC7959. In this case, <b>coap_context_set_block_mode</b>() function must not be called to maintain backward compatibility with applications that did the block handling within the application.</p> 
<p>2.Application sees individual blocks</p><p>By calling <b>coap_context_set_block_mode(context, COAP_BLOCK_USE_LIBCOAP)</b> and using the appropriate functions, the requests for the next block of data is handled automatically by the libcoap layer. Each individual block of data is presented to the application for processing.</p>
<p>By calling <b>coap_get_data_large</b>(), the application can determine if this is the first block or not (using <i>offset</i> value), whether the first block is all the data (<i>offset</i> = 0, <i>length</i> = <i>total</i>) and whether this is the last block (<i>offset</i> + <i>length</i> = <i>total</i>). It is the responsibility of the application to re-assemble the individual blocks into a single body of data.</p>
<p><b>NOTE:</b> <i>total</i> is only an approximation (it will be &gt; <i>offset</i> + <i>length</i>) until the final block is received.</p>
<p>If this is the request handler in a server, the server still needs to return a COAP_RESPONSE_CODE_CONTINUE 2.31 (Continue) response code if the received data is not for the final block, otherwise a COAP_RESPONSE_CODE_CREATED 2.01 (Created) or COAP_RESPONSE_CODE_CHANGED 2.04 (Changed) should be returned.</p> 
<p>3.Application only sees all of the body</p><p>By calling <b>coap_context_set_block_mode(context, COAP_BLOCK_USE_LIBCOAP|COAP_BLOCK_SINGLE_BODY)</b> and using the appropriate functions, the requests for all the blocks of data is handled automatically by the libcoap layer. Only the complete body of the data is presented to the application, unless there is an error.</p>
<p><b>coap_get_data_large</b>() will only return the entire body of data (<i>offset</i> always 0, <i>length</i> = <i>total</i>) and there is no need to re-assemble individual blocks into a large body of data.</p>
<p>In RAM constrained environments, option 2 may be the preferred method.</p> <p>This man page focuses on getting libcoap to do all the work, not how to do it all in the application.</p>
<p>However, if the client supplies a Block1 or Block2 Option in a GET request type PDU where the block number is not 0, this is assumed to be a random access request and any other blocks will not be requested by libcoap even if instructed otherwise.</p>
<p>The functions that are named <b>_large</b> are intended as replacements for the equivalent functions as described in <b>coap_pdu_setup</b>(3).</p> <h2>CALLBACK HANDLER</h2>
<p><b>Callback Type: coap_release_large_data_t</b></p>
 <pre>/**
 * Callback handler for de-allocating the data based on @p app_ptr provided to
 * coap_add_data_large_*() functions following transmission of the supplied
 * data.
 *
 * @param session The session that this data is associated with
 * @param app_ptr The application provided pointer to the
 *                coap_add_data_large_*() functions
 */
typedef void (*coap_release_large_data_t)(coap_session_t *session,
                                          void *app_ptr);</pre> <h2>FUNCTIONS</h2>
<p><b>Function: coap_context_set_block_mode()</b></p>
<p>The <b>coap_context_set_block_mode</b>() function is used to set up the <i>context</i> level <i>block_mode</i> block handling bits for supporting RFC7959 <i>block_mode</i> flows down to a session when a session is created and if the peer does not support the respective block mode, an appropriate bit may get disabled in the session <i>block_mode</i>.</p>
 <pre>#define COAP_BLOCK_USE_LIBCOAP   0x01 /* Use libcoap to do block requests */
#define COAP_BLOCK_SINGLE_BODY   0x02 /* Deliver the data as a single body */
#define COAP_BLOCK_TRY_Q_BLOCK   0x04 /* Try Q-Block method */
#define COAP_BLOCK_USE_M_Q_BLOCK 0x08 /* (Client) Use M bit when recovering Q-Block2 */
#define COAP_BLOCK_NO_PREEMPTIVE_RTAG 0x10 /* (Client) Don't use pre-emptive Request-Tags */
#define COAP_BLOCK_STLESS_FETCH  0x20 /* (Client) Assume server supports stateless FETCH */
#define COAP_BLOCK_STLESS_BLOCK2 0x40 /* (Server) Server is stateless for Block2 transfers */
#define COAP_BLOCK_NOT_RANDOM_BLOCK1 0x80 /* (Server) Disable server handling random order block1 */</pre> <p><i>block_mode</i> is an or’d set of zero or more COAP_BLOCK_* definitions.</p>
<p>If <b>COAP_BLOCK_USE_LIBCOAP</b> is not set, then everything works as per Option 1 above.</p>
<p>If <b>COAP_BLOCK_SINGLE_BODY</b> is set, then the entire body of data is presented to the receiving handler, otherwise each individual block is presented on arrival. To obtain the data, length and current offset, <b>coap_get_data_large</b>() must be used instead of <b>coap_get_data</b>(). It may be appropriate not to set <b>COAP_BLOCK_SINGLE_BODY</b> if there are RAM limitations.</p>
<p><b>NOTE:</b> It is the responsibility of the receiving application to re-assemble the <i>data</i> as appropriate (e.g., using <b>coap_block_build_body</b>()) if <b>COAP_BLOCK_SINGLE_BODY</b> is not set.</p>
<p><b>NOTE:</b> If <b>COAP_BLOCK_SINGLE_BODY</b> is not set, then the CoAP server on receiving request data that is split over multiple data blocks must respond with COAP_RESPONSE_CODE_CONTINUE 2.31 (Continue) response code if the received data is not for the final block, otherwise a COAP_RESPONSE_CODE_CREATED 2.01 (Created) or COAP_RESPONSE_CODE_CHANGED 2.04 (Changed) should be returned.</p>
<p>To indicate support for Q-Block-1 and Q-Block2, <b>COAP_BLOCK_TRY_Q_BLOCK</b> needs to be set on both the client and server. <b>COAP_BLOCK_SINGLE_BODY</b> is assumed to be set if using Q-Block as the data will always be presented as a single body. If <b>COAP_BLOCK_USE_M_Q_BLOCK</b> is defined, then the <i>M</i> bit version of recovery will be used if possible.</p>
<p>If <b>COAP_BLOCK_USE_LIBCOAP</b> is set, then any PDUs presented to the application handlers will get the tokens set back to the initiating token so that requests can be matched with responses even if different tokens had to be used for the series of packet interchanges. Furthermore, if <b>COAP_BLOCK_SINGLE_BODY</b> is set, then the PDU that presents the entire body will have any BlockX or Q-BlockX option removed.</p>
<p><b>NOTE:</b> <b>COAP_BLOCK_USE_LIBCOAP</b> must be set if libcoap is to do all the block tracking and requesting, otherwise the application will have to do all of this work (the default if <b>coap_context_set_block_mode</b>() is not called).</p>
<p>If <b>COAP_BLOCK_NO_PREEMPTIVE_RTAG</b> is set, then Request-Tag options are only sent when a large amount of data is being sent to the server using the Block1 option. Otherwise, a Request-Tag option is sent with any request (apart from DELETE) on the off chance that there may be multiple Block2 based responses for multiple requests to the same resource that need to be differentiated between.</p>
<p>If <b>COAP_BLOCK_STLESS_FETCH</b> is set, then it is assumed that the server supports stateless support for FETCH requests - in other words, the FETCH request always includes the FETCH data when requesting the next block of data from the server when using Block2.</p>
<p>If <b>COAP_BLOCK_STLESS_BLOCK2</b> is set, then the server does not maintain state for any data returned that uses Block2 to split up the data chunks. The application is called for every request to get the complete set of data which is then split into the separate Block2 responses as appropriate.</p>
<p>If <b>COAP_BLOCK_NOT_RANDOM_BLOCK1</b> is set, then the server does not allow any Block1 packets arriving in the wrong block number order by returning 4.08 error codes. Normally this should not be set as networks can re-order the arrival of UDP packets, in particular this may happen if NON is being used for Block1 by the client.</p>
<p><b>NOTE:</b> This is ignored if Q-Block1 is being used.</p>
<p><b>Function: coap_context_set_max_block_size()</b></p>
<p>The <b>coap_context_set_max_block_size</b>() function is used to set the <i>max_block_size</i> in the <i>context</i> that a server supports when the Block1 or Block2 options are used. This must be set before a server session is created.</p>
<p><b>Function: coap_add_data_large_request()</b></p>
<p>The <b>coap_add_data_large_request</b>() function is similar to <b>coap_add_data</b>(), but supports the transmission of data that has a body size that is potentially larger than can be fitted into a single client request PDU. The specified payload <i>data</i> of length <i>length</i> is associated with the <i>session</i> with the first block of data added to the PDU <i>pdu</i> along with the appropriate CoAP options such as (Q-)Block1, Size1 and Request-Tag if the data does not fit in a single PDU.</p>
<p>When the block receipt has been acknowledged by the peer, the library will then send the next block of data until all the data has been transmitted.</p>
<p>The <i>data</i> passed to the function <b>coap_add_data_large_request</b>() must exist until all blocks have been transmitted. The callback function <i>release_func</i> can be used to release storage that has been dynamically allocated to hold the transmit data. If not NULL, the callback function is called once the final block of <i>data</i> has been transmitted. The user-defined parameter <i>app_ptr</i> is the same value that was passed to <b>coap_add_data_large_request</b>(). Even if there is an error return, <i>release_func</i> (if set) is always called.</p>
<p><b>NOTE:</b> This function must only be called once per <i>pdu</i>.</p>
<p><b>NOTE:</b> Options cannot be added to the <i>pdu</i> after coap_add_data_large_request() is called.</p>
<p><b>Function: coap_add_data_large_response()</b></p>
<p>The <b>coap_add_data_large_response</b>() function is responsible for handling the server’s large responses to requests. <b>coap_add_data_large_response</b>() should be used as a direct replacement for <b>coap_add_data</b>() if it is possible that the <i>length</i> of <i>data</i> will not fit in a single server’s response pdu. This function adds in the initial part of the payload <i>data</i> of length <i>length</i> to the PDU <i>pdu</i>.</p>
<p>The <i>data</i> passed to the function <b>coap_add_data_large_response</b>() must exist until all blocks have been transmitted. The callback function <i>release_func</i> can be used to release storage that has been dynamically allocated to hold the transmit data. If not NULL, the callback function is called once the final block of <i>data</i> has been transmitted. The user-defined parameter <i>app_ptr</i> is the same value that was passed to <b>coap_add_data_large_response</b>(). Even if there is an error return, <i>release_func</i> (if set) is always called.</p>
<p>It also adds in the appropriate CoAP options such as Block2, Size2 and ETag to handle block-wise transfer if the data does not fit in a single PDU.</p>
<p><i>resource</i>, <i>query</i>, <i>session</i>, <i>request</i>, and <i>response</i> are the same parameters as in the called resource handler that invokes <b>coap_add_data_large_response</b>(). If <i>etag</i> is 0, then a unique ETag value will be generated, else is the ETag value to use. The <i>media_type</i> is for the format of the <i>data</i> and <i>maxage</i> defines the lifetime of the response. If <i>maxage</i> is set to -1, then the Max-Age option does not get included (which indicates the default value of 60 seconds according to &quot;RFC7252 5.6.1. Freshness Model&quot;).</p>
<p>The application request handler for the resource is only called once instead of potentially multiple times.</p>
<p><b>NOTE:</b> This function must only be called once per <i>pdu</i>.</p>
<p><b>NOTE:</b> Options cannot be added to the <i>pdu</i> after coap_add_data_large_request() is called.</p>
<p><b>Function: coap_get_data_large()</b></p>
<p>The <b>coap_get_data_large</b>() function is used abstract from the <i>pdu</i> information about the received data by updating <i>length</i> with the length of data available, <i>data</i> with a pointer to where the data is located, <i>offset</i> with where this block of data starts and <i>total</i> with the total amount of data. <i>offset</i> will always be zero if block_mode includes COAP_BLOCK_SINGLE_BODY. All of the body’s data has been received if &quot;<i>offset</i> + <i>length</i> == <i>total</i>&quot;.</p>
<p><b>NOTE:</b> <i>total</i> is potentially only an indication of the total size of the body and is only exact when all of the data has been received.</p>
<p><b>Function: coap_block_build_body()</b></p>
<p>The <b>coap_block_build_body</b>() function is used to re-assemble the received data as returned by <b>coap_get_data_large</b>() into a single blob of data. Data from <i>data</i> of length <i>length</i> starting from offset <i>offset</i> is added to <i>body_data</i>. The resultant state of <i>body_data</i> is returned. If <i>body_data</i> is NULL, or <i>total</i> is larger than the current size of <i>body_data</i>, then <i>body_data</i> is re-allocated and returned. If there is an error, <i>body_data</i> gets de-allocated.</p>
<p>If <i>block_mode</i> (as set by <b>coap_context_set_block_mode</b>()) includes COAP_BLOCK_SINGLE_BODY, then the request/response handler will only get called once with the entire body containing the data from all of the individual blocks. If there is a change of data during the blocks receipt (e.g., ETag value changes), then the entire set of data is re-requested and the partial body dropped.</p>
<p><b>Function: coap_q_block_is_supported()</b></p>
<p>The <b>coap_q_block_is_supported</b>() function is used to determine whether libcoap has been build with Q-Block support or not.</p> <h2>RETURN VALUES</h2>
<p><b>coap_add_data_large_request</b>(), <b>coap_add_data_large_response</b>(), and <b>coap_get_data_large</b>() return 0 on failure, 1 on success.</p>
<p><b>coap_block_build_body</b>() returns the current state of the body’s data (which may have some missing gaps) or NULL on error.</p>
<p><b>coap_context_set_max_block_size</b>() returns 0 on failure, 1 on success.</p>
<p><b>coap_q_block_is_supported</b>() returns 0 on failure, 1 on success.</p> <h2>EXAMPLES</h2>
<p><b>Setup PDU and Transmit</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
static int
build_send_pdu(coap_context_t *context, coap_session_t *session,
               uint8_t msgtype, uint8_t request_code, const char *path,
               const char *query, unsigned char *data, size_t length,
               int observe) {
  coap_pdu_t *pdu;
  uint8_t buf[8];
  size_t buflen;
  coap_optlist_t *optlist_chain = NULL;
  /* Remove (void) definition if variable is used */
  (void)context;
  /* Create the pdu with the appropriate options */
  pdu = coap_pdu_init(msgtype, request_code, coap_new_message_id(session),
                      coap_session_max_pdu_size(session));
  if (!pdu)
    return 0;
  /*
   * Create unique token for this request for handling unsolicited /
   * delayed responses
   */
  coap_session_new_token(session, &amp;buflen, buf);
  if (!coap_add_token(pdu, buflen, buf)) {
    coap_log_debug(&quot;cannot add token to request\n&quot;);
    goto error;
  }
  if (path) {
    /* Add in the Uri-Path options */
    if (!coap_path_into_optlist((const uint8_t *)path, strlen(path),
                                COAP_OPTION_URI_PATH, &amp;optlist_chain))
      goto error;
  }
  if (query) {
    /* Add in the Uri-Query options */
    if (!coap_query_into_optlist((const uint8_t *)query, strlen(query),
                                 COAP_OPTION_URI_QUERY, &amp;optlist_chain))
      goto error;
  }
  if (request_code == COAP_REQUEST_GET &amp;&amp; observe) {
    /* Indicate that we want to observe this resource */
    if (!coap_insert_optlist(&amp;optlist_chain,
                             coap_new_optlist(COAP_OPTION_OBSERVE,
                                              coap_encode_var_safe(buf, sizeof(buf),
                                                  COAP_OBSERVE_ESTABLISH), buf)
                            ))
      goto error;
  }
  /* ... Other code / options etc. ... */
  /* Add in all the options (after internal sorting) to the pdu */
  if (!coap_add_optlist_pdu(pdu, &amp;optlist_chain))
    goto error;
  if (data &amp;&amp; length) {
    /* Add in the specified data */
    if (!coap_add_data_large_request(session, pdu, length, data, NULL, NULL))
      goto error;
  }
  if (coap_send(session, pdu) == COAP_INVALID_MID)
    goto error;
  coap_delete_optlist(optlist_chain);
  return 1;
error:
  if (pdu)
    coap_delete_pdu(pdu);
  coap_delete_optlist(optlist_chain);
  return 0;
}
int
main(int argc, char *argv[]) {
  coap_context_t *context = NULL;
  coap_session_t *session = NULL;
  unsigned char *data = NULL;
  size_t data_length = 0;
  (void)argc;
  (void)argv;
  /* Initialize libcoap library */
  coap_startup();
  /* ... Set up context, session etc. ... */
  /* Set up using libcoap to do the block work */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* ... Other code etc. ... */
  /* .. build data and define data_length ... */
  build_send_pdu(context, session, COAP_MESSAGE_CON, COAP_REQUEST_PUT,
                 &quot;/example/uri&quot;, NULL, data, data_length, 0);
  /* ... Other code etc. ... */
  coap_cleanup();
  return 0;
}</pre> <p><b>Resource Request Handler Response PDU Update</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;stdio.h&gt;
static void
hnd_get_time(coap_resource_t *resource, coap_session_t *session,
             const coap_pdu_t *request, const coap_string_t *query,
             coap_pdu_t *response) {
  unsigned char buf[40];
  size_t len;
  time_t now;
  /* ... Additional analysis code for resource, request pdu etc.  ... */
  /* After analysis, generate a failure response and return if needed */
  now = time(NULL);
  if (query != NULL &amp;&amp; coap_string_equal(query, coap_make_str_const(&quot;secs&quot;))) {
    /* Output secs since Jan 1 1970 */
    len = snprintf((char *)buf, sizeof(buf), &quot;%lu&quot;, now);
  } else {
    /* Output human-readable time */
    struct tm *tmp;
    tmp = gmtime(&amp;now);
    if (!tmp) {
      /* If 'now' is not valid */
      coap_pdu_set_code(response, COAP_RESPONSE_CODE_NOT_FOUND);
      return;
    }
    len = strftime((char *)buf, sizeof(buf), &quot;%b %d %H:%M:%S&quot;, tmp);
  }
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_CONTENT);
  /*
   * Invoke coap_add_data_large_response() to do all the hard work.
   * [A good practice, even though ins this case, the amount of data is small]
   *
   * Define the format - COAP_MEDIATYPE_TEXT_PLAIN - to add in
   * Define how long this response is valid for (secs) - 1 - to add in.
   *
   * Observe Option added internally if needed within the function
   * Block2 Option added internally if output too large
   * Size2 Option added internally
   * ETag Option added internally
   */
  coap_add_data_large_response(resource, session, request, response,
                               query, COAP_MEDIATYPE_TEXT_PLAIN, 1, 0,
                               len,
                               buf,
                               NULL, NULL);
  /*
   * When request handler returns, the response pdu will get automatically
   * sent, unless the pdu code is not updated and this is a NON or TCP based
   * request.
   */
}
int
main(int argc, char *argv[]) {
  coap_context_t *context = NULL;
  coap_resource_t *r;
  coap_resource_t *time_resource;
  int not_exit = 1;
  /* Initialize libcoap library */
  coap_startup();
  (void)argc;
  (void)argv;
  /* ... Set up context etc. ... */
  /* Set up using libcoap to do the block work */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* Create a resource to return time */
  r = coap_resource_init(coap_make_str_const(&quot;time&quot;),
                         COAP_RESOURCE_FLAGS_NOTIFY_CON);
  coap_resource_set_get_observable(r, 1);
  coap_register_request_handler(r, COAP_REQUEST_GET, hnd_get_time);
  /* Document resource for 'time' request */
  coap_add_attr(r, coap_make_str_const(&quot;ct&quot;), coap_make_str_const(&quot;0&quot;), 0);
  coap_add_attr(r, coap_make_str_const(&quot;title&quot;),
                coap_make_str_const(&quot;\&quot;Internal Clock\&quot;&quot;), 0);
  coap_add_attr(r, coap_make_str_const(&quot;rt&quot;), coap_make_str_const(&quot;\&quot;secs\&quot;&quot;),
                0);
  coap_add_attr(r, coap_make_str_const(&quot;if&quot;), coap_make_str_const(&quot;\&quot;clock\&quot;&quot;),
                0);
  coap_add_resource(context, r);
  time_resource = r;
  /* ... Loop waiting for incoming traffic ... */
  while (!not_exit) {
    coap_io_process(context, 1000);
    /* Cause a notification to anyone Observing 'time' */
    coap_resource_notify_observers(time_resource, NULL);
  }
  /* Clean up */
  coap_free_context(context);
  coap_cleanup();
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_init</b>(3) <b>coap_pdu_setup</b>(3), <b>coap_observe</b>(3), and <b>coap_resource</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC7959: Block-Wise Transfers in the Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
