---
title: "coap_persist_set_observe_num(3)"
name: "coap_persist_set_observe_num"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_persist_set_observe_num/"
description: "coap_persist, coap_persist_startup, coap_persist_stop, coap_persist_track_funcs, coap_persist_observe_add, coap_persist_set_observe_num – Work with CoAP persist support"
---

<p>coap_persist, coap_persist_startup, coap_persist_stop, coap_persist_track_funcs, coap_persist_observe_add, coap_persist_set_observe_num – Work with CoAP persist support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
int coap_persist_startup(coap_context_t *context, const char *dyn_resource_save_file, const char *observe_save_file, const char *obs_cnt_save_file, uint32_t save_freq);
void coap_persist_stop(coap_context_t *context);
void coap_persist_track_funcs(coap_context_t *context, coap_observe_added_t observe_added, coap_observe_deleted_t observe_deleted, coap_track_observe_value_t track_observe_value, coap_dyn_resource_added_t dyn_resource_added, coap_resource_deleted_t resource_deleted, uint32_t save_freq, void *user_data);
coap_subscription_t *coap_persist_observe_add(coap_context_t *context, coap_proto_t e_proto, const coap_address_t *e_listen_addr, const coap_addr_tuple_t *s_addr_info, const coap_bin_const_t *raw_packet, const coap_bin_const_t *oscore_info);
void coap_persist_set_observe_num(coap_resource_t *resource, uint32_t start_observe_no);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>When a coap-server is restarted, state information does not usually persist over the restart. libcoap has optional compiled in support for maintaining resources that were dynamically created, tracking ongoing observe subscriptions and maintaining OSCORE protection.</p>
<p>There are callbacks provided to support doing this as an alternative persist storage in the coap-server application.</p>
<p><b>NOTE:</b> The observe persist support is only available for UDP sessions.</p>
<p>When using the libcoap compiled in support, only two functions need to be called by the application. <b>coap_persist_startup</b>() defines the file names to use for maintaining the persist information over an application restart, and <b>coap_persist_stop</b>() is called to preserve any persist information over the server restart.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_persist_startup()</b></p>
<p>The <b>coap_persist_startup</b>() function is used to enable persist tracking for <i>context</i> so when a coap-server is restarted, the persist tracked information can be added back in for the server logic. <i>dyn_resource_save_file</i> is used to save the current list of resources created from a request to the unknown resource. <i>observe_save_file</i> is used to save the current list of active observe subscriptions. <i>obs_cnt_save_file</i> is used to save the current observe counter used when sending an observe unsolicited response. <i>obs_cnt_save_file</i> only gets updated every <i>save_freq</i> updates.</p>
<p>If any of the files exist and are not empty, when <b>coap_persist_startup</b>() is called, the information is loaded back into the server logic, and for the active observe subscriptions a new server session is created for sending out the ongoing observe updates (UDP only supported).</p>
<p>If a file is defined as NULL, then that particular persist information is not tracked by the libcoap module. This allows a combination of <b>coap_persist_track_funcs</b>() for customized persist tracking followed by a call to <b>coap_persist_startup</b>().</p>
<p><b>Function: coap_persist_stop()</b></p>
<p>The <b>coap_persist_stop</b>() function is used to disable any current persist tracking as set up by <b>coap_persist_startup</b>() for <i>context</i> and preserve the tracking for when the coap-server application restarts.</p>
<p>If using <b>coap_persist_track_funcs</b>(), then calling <b>coap_persist_stop</b>() will stop any 4.04 unsolicited response messages being sent when a resource that has an active observe subscription is deleted (as happens when <b>coap_free_context</b>() is subsequentially called).</p>
<p><b>Function: coap_persist_track_funcs()</b></p>
<p>The <b>coap_persist_track_funcs</b>() function is used to setup callback functions associated with <i>context</i> that track information so that the current tracked information state can be rebuilt following a server application restart. It is the responsibility of the server application to track the appropriate information.</p>
<p>The <i>observe_added</i> callback function prototype, called when a client subscribes to a resource for observation, is defined as:</p>
 <pre>/**
 * Callback handler definition called when a new observe has been set up,
 * as defined in coap_persist_track_funcs().
 *
 * @param session The current session.
 * @param observe_key The pointer to the subscription.
 * @param e_proto The CoAP protocol in use for the session / endpoint.
 * @param e_listen_addr The IP/port that the endpoint is listening on.
 * @param s_addr_info Local / Remote IP addresses. ports etc. of session.
 * @param raw_packet L7 packet as seen on the wire (could be concatenated if
 *                   Block1 FETCH is being used).
 * @param oscore_info Has OSCORE information if OSCORE is protecting the
 *                    session or NULL if OSCORE is not in use.
 * @param user_data Application provided information from
 *                  coap_persist_track_funcs().
 *
 * @return @c 1 if success else @c 0.
 */
typedef int (*coap_observe_added_t)(coap_session_t *session,
                                    coap_subscription_t *observe_key,
                                    coap_proto_t e_proto,
                                    coap_address_t *e_listen_addr,
                                    coap_addr_tuple_t *s_addr_info,
                                    coap_bin_const_t *raw_packet,
                                    coap_bin_const_t *oscore_info,
                                    void *user_data);</pre> <p>The <i>observe_deleted</i> callback function prototype, called when a client removes the subscription to a resource for observation, is defined as:</p>
 <pre>/**
 * Callback handler definition called when an observe is being removed,
 * as defined in coap_persist_track_funcs().
 *
 * @param session The current session.
 * @param observe_key The pointer to the subscription.
 * @param user_data Application provided information from
 *                  coap_persist_track_funcs().
 *
 * @return @c 1 if success else @c 0.
 */
typedef int (*coap_observe_deleted_t)(coap_session_t *session,
                                      coap_subscription_t *observe_key,
                                      void *user_data);</pre> <p>The <i>track_observe_value</i> callback function prototype, called when a new unsolicited observe response is went (every <i>save_freq</i>), is defined as:</p>
 <pre>/**
 * Callback handler definition called when an observe unsolicited response is
 * being sent, as defined in coap_persist_track_funcs().
 *
 * Note: This will only get called every save_freq as defined by
 * coap_persist_track_funcs().
 *
 * @param context The current CoAP context.
 * @param resource_name The uri path name of the resource.
 * @param observe_num The current observe value just sent.
 * @param user_data Application provided information from
 *                  coap_persist_track_funcs().
 *
 * @return @c 1 if success else @c 0.
 */
typedef int (*coap_track_observe_value_t)(coap_context_t *context,
                                          coap_str_const_t *resource_name,
                                          uint32_t observe_num,
                                          void *user_data);</pre> <p>The <i>dyn_resource_added</i> callback function prototype, called whenever a resource is created from a request that is calling the resource unknown handler, is defined as:</p>
 <pre>/**
 * Callback handler definition called when a dynamic resource is getting
 * created, as defined in coap_persist_track_funcs().
 *
 * @param session The current CoAP session.
 * @param resource_name The uri path name of the resource.
 * @param raw_packet L7 packet as seen on the wire (could be concatenated if
 *                   Block1 PUT/POST/FETCH used to create resource).
 * @param user_data Application provided information from
 *                  coap_persist_track_funcs().
 *
 * @return @c 1 if success else @c 0.
 */
typedef int (*coap_dyn_resource_added_t)(coap_session_t *session,
                                         coap_str_const_t *resource_name,
                                         coap_bin_const_t *raw_packet,
                                         void *user_data);</pre> <p>The <i>resource_deleted</i> callback function prototype, called whenever a resource is deleted, is defined as:</p>
 <pre>/**
 * Callback handler definition called when resource is removed,
 * as defined in coap_persist_track_funcs().
 *
 * This will remove any dynamic resources that are being tracked as well
 * as any observe value tracking.
 *
 * @param context The current CoAP context.
 * @param resource_name The uri path name of the resource.
 * @param user_data Application provided information from
 *                  coap_persist_track_funcs().
 *
 * @return @c 1 if success else @c 0.
 */
typedef int (*coap_resource_deleted_t)(coap_context_t *context,
                                       coap_str_const_t *resource_name,
                                       void *user_data);</pre> <p><i>save_freq</i> defines the frequency of the update to the observe value when libcoap calls <i>track_observe_value</i>. <i>user_data</i> is application defined and is passed into all of the callback handlers.</p>
<p><b>Function: coap_persist_observe_add()</b></p>
<p>The <b>coap_persist_observe_add</b>() function is used to set up a session and a observe subscription request (typically following a server reboot) so that a client can continue to receive unsolicited observe responses without having to establish a new session and issue a new observe subscription request. The new session is associated with the endpoint defined by <i>e_proto</i> and <i>e_listen_address</i>. The session has the IP addresses as defined by <i>s_addr_info</i>. <i>raw_packet</i> contains the layer 7 of the IP packet that was originally used to request the observe subscription. Optional <i>oscore_info</i> defines the OSCORE information if packets are protected by OSCORE. <i>e_proto</i>, <i>e_listen_addr</i>, <i>s_addr_info</i>, <i>raw_packet</i> and <i>oscore_info</i> are the same as passed into the <i>coap_observe_added_t</i> callback.</p>
<p><b>Function: coap_persist_set_observe_num()</b></p>
<p>The <b>coap_persist_set_observe_num</b>() function is used to update the <i>resource</i>'s current observe counter to start from <i>start_observe_no</i> instead of 0,</p> <h2>RETURN VALUES</h2>
<p><b>coap_persist_startup</b>() returns 1 on success else 0.</p>
<p><b>coap_persist_observe_add</b>() returns a newly created observe subscription or NULL on failure.</p> <h2>EXAMPLES</h2>
<p><b>Simple Time Server</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;stdio.h&gt;
coap_resource_t *time_resource = NULL;
/* specific GET &quot;time&quot; handler, called from hnd_get_generic() */
static void
hnd_get_time(coap_resource_t *resource, coap_session_t *session,
             const coap_pdu_t *request, const coap_string_t *query,
             coap_pdu_t *response) {
  unsigned char buf[40];
  size_t len;
  time_t now;
  (void)resource;
  (void)session;
  /* ... Additional analysis code for resource, request pdu etc.  ... */
  /* After analysis, generate a suitable response */
  /* Note that token, if set, is already in the response pdu */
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
   *
   * Define the format - COAP_MEDIATYPE_TEXT_PLAIN - to add in
   * Define how long this response is valid for (secs) - 1 - to add in.
   * ETAG Option added internally with unique value as param set to 0
   *
   * OBSERVE Option added internally if needed within the function
   * BLOCK2 Option added internally if output too large
   * SIZE2 Option added internally
   */
  coap_add_data_large_response(resource, session, request, response,
                               query, COAP_MEDIATYPE_TEXT_PLAIN, 1, 0,
                               len,
                               buf, NULL, NULL);
}
/* Generic GET handler */
static void
hnd_get_generic(coap_resource_t *resource, coap_session_t *session,
                const coap_pdu_t *request, const coap_string_t *query,
                coap_pdu_t *response) {
  coap_str_const_t *uri_path = coap_resource_get_uri_path(resource);
  if (!uri_path) {
    /* Unexpected Failure */
    coap_pdu_set_code(response, COAP_RESPONSE_CODE_BAD_REQUEST);
    return;
  }
  /* Is this the &quot;time&quot; resource&quot; ? */
  if (coap_string_equal(uri_path, coap_make_str_const(&quot;time&quot;))) {
    hnd_get_time(resource, session, request, query, response);
    return;
  }
  /* Other resources code */
  /* Failure response */
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_BAD_REQUEST);
}
/* Initialize generic GET handler */
static void
init_resources(coap_context_t *ctx) {
  coap_resource_t *r;
  /* Create a resource to return return or update time */
  r = coap_resource_init(coap_make_str_const(&quot;time&quot;),
                         COAP_RESOURCE_FLAGS_NOTIFY_CON);
  /* We are using a generic GET handler here */
  coap_register_request_handler(r, COAP_REQUEST_GET, hnd_get_generic);
  coap_resource_set_get_observable(r, 1);
  coap_add_resource(ctx, r);
  time_resource = r;
}
int
main(int argc, char *argv[]) {
  coap_context_t *ctx = NULL;
  coap_endpoint_t *ep = NULL;
  coap_address_t addr;
  unsigned wait_ms;
  struct timeval tv_last = {0, 0};
  /* Remove (void) definition if variable is used */
  (void)argc;
  (void)argv;
  /* Initialize libcoap library */
  coap_startup();
  memset(&amp;tv_last, 0, sizeof(tv_last));
  /* Create the libcoap context */
  ctx = coap_new_context(NULL);
  if (!ctx) {
    exit(1);
  }
  /* See coap_block(3) */
  coap_context_set_block_mode(ctx,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  coap_address_init(&amp;addr);
  addr.addr.sa.sa_family = AF_INET;
  addr.addr.sin.sin_port = ntohs(COAP_DEFAULT_PORT);
  ep = coap_new_endpoint(ctx, &amp;addr, COAP_PROTO_UDP);
  /* Other Set up Code */
  init_resources(ctx);
  if (!coap_persist_startup(ctx,
                            &quot;/tmp/coap_dyn_resource_save_file&quot;,
                            &quot;/tmp/coap_observe_save_file&quot;,
                            &quot;/tmp/coap_obs_cnt_save_file&quot;, 10)) {
    fprintf(stderr, &quot;Unable to set up persist logic\n&quot;);
    exit(1);
  }
  wait_ms = COAP_RESOURCE_CHECK_TIME * 1000;
  while (1) {
    int result = coap_io_process(ctx, wait_ms);
    if (result &lt; 0) {
      break;
    } else if (result &amp;&amp; (unsigned)result &lt; wait_ms) {
      /* decrement if there is a result wait time returned */
      wait_ms -= result;
    } else {
      /*
       * result == 0, or result &gt;= wait_ms
       * (wait_ms could have decremented to a small value, below
       * the granularity of the timer in coap_io_process() and hence
       * result == 0)
       */
      wait_ms = COAP_RESOURCE_CHECK_TIME * 1000;
    }
    if (time_resource) {
      struct timeval tv_now;
      if (gettimeofday(&amp;tv_now, NULL) == 0) {
        if (tv_last.tv_sec != tv_now.tv_sec) {
          /* Happens once per second */
          tv_last = tv_now;
          coap_resource_notify_observers(time_resource, NULL);
        }
        /* need to wait until next second starts if wait_ms is too large */
        unsigned next_sec_ms = 1000 - (tv_now.tv_usec / 1000);
        if (next_sec_ms &amp;&amp; next_sec_ms &lt; wait_ms)
          wait_ms = next_sec_ms;
      }
    }
  }
  coap_persist_stop(ctx);
  coap_free_context(ctx);
  coap_cleanup();
  exit(0);
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_block</b>(3), <b>coap_context</b>(3), <b>coap_handler</b>(3), <b>coap_init</b>(3), <b>coap_observe</b>(3), <b>coap_pdu_setup</b>(3), <b>coap_resource</b>(3) and <b>coap_session</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC7641: Observing Resources in the Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8613: Object Security for Constrained RESTful Environments (OSCORE)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
