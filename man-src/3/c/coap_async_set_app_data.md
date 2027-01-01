---
title: "coap_async_set_app_data(3)"
name: "coap_async_set_app_data"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_async_set_app_data/"
description: "coap_async, coap_register_async, coap_async_trigger, coap_async_set_delay, coap_find_async, coap_free_async, coap_async_set_app_data, coap_async_get_app_data – Work with CoAP async support"
---

<p>coap_async, coap_register_async, coap_async_trigger, coap_async_set_delay, coap_find_async, coap_free_async, coap_async_set_app_data, coap_async_get_app_data – Work with CoAP async support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_async_t *coap_register_async(coap_session_t *session, const coap_pdu_t *request, coap_tick_t delay);
void coap_async_trigger(coap_async_t *async);
void coap_async_set_delay(coap_async_t *async, coap_tick_t delay);
void coap_free_async(coap_session_t *session, coap_async_t *async);
coap_async_t *coap_find_async(coap_session_t *session, coap_bin_const_t token);
void coap_async_set_app_data(coap_async_t *async, void *app_data);
void *coap_async_get_app_data(const coap_async_t *async);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>CoAP server responses can be piggybacked (&quot;RFC7252 5.2.1. Piggybacked&quot;) or separate (&quot;RFC7252 5.2.2. Separate&quot;).</p>
<p>For piggybacked responses, the response packet contains both the status and any data.</p>
<p>For separate responses, there is an initial empty ACK response (Confirmable only - to stop the client re-transmitting the request) followed at a later time by a packet containing the status and any data.</p>
<p>Usually responses are piggybacked, but this man page focuses on a mechanism for providing separate (async) support.</p>
<p><b>NOTE:</b> If a server is providing Proxy support, then the server code should return from the request handler with no response code set (i.e. respond with empty ACK) and then send back the response as provided by the upstream server when received, so no need to use the async support.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_register_async()</b></p>
<p>The <b>coap_register_async</b>() function is used to set up an asynchronous delayed request for the <i>request</i> PDU associated with the <i>session</i>. The application request handler will get called with a copy of <i>request</i> after <i>delay</i> ticks which will then cause a response to be sent. If <i>delay</i> is 0, then the application request handler will not get called until <b>coap_async_trigger</b>() or <b>coap_async_set_delay</b>() is called.</p>
<p><b>Function: coap_async_trigger()</b></p>
<p>The <b>coap_async_trigger</b>() function is used to expire the delay for the <i>async</i> definition, so the application request handler is almost immediately called.</p>
<p><b>Function: coap_async_set_delay()</b></p>
<p>The <b>coap_async_set_delay</b>() function is used to update the remaining <i>delay</i> before the application request handler is called for the <i>async</i> definition. If <i>delay</i> is set to 0, then the application request handler will not get called.</p>
<p>An example of usage here is <b>coap_register_async</b>() sets <i>delay</i> to 0, and then when the response is ready at an indeterminate point in the future, <b>coap_async_set_delay</b>() is called setting <i>delay</i> to 1. Alternatively, <b>coap_async_trigger</b>() can be called.</p>
<p><b>Function: coap_free_async()</b></p>
<p>The <b>coap_free_async</b>() function is used to delete an <i>async</i> definition.</p>
<p><b>Function: coap_find_async()</b></p>
<p>The <b>coap_find_async</b>() function is used to determine if there is an async definition based on the <i>session</i> and token <i>token</i>.</p>
<p><b>Function: coap_async_set_app_data()</b></p>
<p>The <b>coap_async_set_app_data</b>() function is used to add in user defined <i>app_data</i> to the <i>async</i> definition. It is the responsibility of the application to release this data if appropriate. This would usually be done when the application request handler is called under <i>async</i> control.</p>
<p><b>Function: coap_async_get_app_data()</b></p>
<p>The <b>coap_async_get_app_data</b>() function is used to retrieve any defined application data from the <i>async</i> definition.</p> <h2>RETURN VALUES</h2>
<p><b>coap_register_async</b>() and <b>coap_find_async</b>() return a pointer to an async definition or NULL if there is an error.</p>
<p><b>coap_async_get_app_data</b>() returns a pointer to the user defined data.</p> <h2>EXAMPLES</h2>
<p><b>CoAP Server Non-Encrypted Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
/*
 * This example is used to demonstrate how to set up and use a &quot;separate&quot;
 * response (empty ACK followed by data response at a later stage).
 */
static void
hnd_get_with_delay(coap_session_t *session,
                   coap_resource_t *resource,
                   coap_pdu_t *request,
                   coap_string_t *query,
                   coap_pdu_t *response) {
  unsigned long delay = 5;
  size_t size;
  coap_async_t *async;
  coap_bin_const_t token = coap_pdu_get_token(request);
  /*
   * See if this is the initial, or delayed request
   */
  async = coap_find_async(session, token);
  if (!async) {
    /* Set up an async request to trigger delay in the future */
    if (query) {
      const uint8_t *p = query-&gt;s;
      delay = 0;
      for (size = query-&gt;length; size; --size, ++p)
        delay = delay * 10 + (*p - '0');
      if (delay == 0) {
        coap_log_info(&quot;async: delay of 0 not supported\n&quot;);
        coap_pdu_set_code(response, COAP_RESPONSE_CODE_BAD_REQUEST);
        return;
      }
    }
    async = coap_register_async(session,
                                request,
                                COAP_TICKS_PER_SECOND * delay);
    if (async == NULL) {
      coap_pdu_set_code(response, COAP_RESPONSE_CODE_SERVICE_UNAVAILABLE);
      return;
    }
    /*
     * Not setting response code will cause empty ACK to be sent
     * if Confirmable
     */
    return;
  }
  /* async is set up, so this is the delayed request */
  /* remove any stored app data associated with 'async' here */
  /* Send back the appropriate data */
  coap_add_data_large_response(resource, session, request, response,
                               query, COAP_MEDIATYPE_TEXT_PLAIN, -1, 0, 4,
                               (const uint8_t *)&quot;done&quot;, NULL, NULL);
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_CONTENT);
  /* async is automatically removed by libcoap on return from this handler */
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_handler</b>(3) and <b>coap_supported</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
