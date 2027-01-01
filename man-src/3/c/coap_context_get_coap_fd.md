---
title: "coap_context_get_coap_fd(3)"
name: "coap_context_get_coap_fd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_context_get_coap_fd/"
description: "coap_context_get_coap_fd – Work with CoAP I/O to do the packet send and receives"
---

<p>coap_io, coap_io_process, coap_io_process_with_fds, coap_context_get_coap_fd, coap_io_prepare_io, coap_io_do_io, coap_io_prepare_epoll, coap_io_do_epoll, coap_io_pending, coap_can_exit – Work with CoAP I/O to do the packet send and receives</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
int coap_io_process(coap_context_t *context, uint32_t timeout_ms);
int coap_io_process_with_fds(coap_context_t *context, uint32_t timeout_ms, int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds);
int coap_context_get_coap_fd(const coap_context_t *context);
unsigned int coap_io_prepare_io(coap_context_t *context, coap_socket_t *sockets[], unsigned int max_sockets, unsigned int *num_sockets, coap_tick_t now);
void coap_io_do_io(coap_context_t *context, coap_tick_t now);
unsigned int coap_io_prepare_epoll(coap_context_t *context, coap_tick_t now);
void coap_io_do_epoll(coap_context_t *context, struct epoll_event *events, size_t nevents);
int coap_io_pending(coap_context_t *context);
int coap_can_exit(coap_context_t *context);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>After setting up all the contexts, resources, endpoints sessions etc., the underlying CoAP and (D)TLS need to send (and possible re-send) created packets as well as receive packets for processing.</p>
<p>The <b>coap_io_process</b>() function is the primary function applications should use. There are internal functions that <b>coap_io_process</b>() calls which are available to use if absolutely necessary. These internal functions and how to use them is different depending on whether libcoap has been compiled to use <b>epoll</b> (Linux systems only) or not.</p>
<p>For <b>epoll</b> libcoap, <b>coap_io_process</b>() in simple terms calls <b>coap_io_prepare_epoll</b>(), does an <b>epoll_wait</b>() and then calls <b>coap_io_do_epoll</b>() if needed to make sure that all event based i/o has been completed.</p>
<p>For <b>non-epoll</b> libcoap, <b>coap_io_process</b>() in simple terms calls <b>coap_io_prepare_io</b>() to set up sockets[], sets up all of the <b>select</b>() parameters based on the COAP_SOCKET_WANT* values in the sockets[], does a <b>select</b>(), updates the sockets[] with COAP_SOCKET_CAN_* as appropriate and then calls <b>coap_io_do_io</b>() to make sure that all current i/o has been completed.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_io_process()</b></p>
<p>The <b>coap_io_process</b>() function will process any outstanding packets to send for the specified <i>context</i>, process any available input packets and then wait for processing any new input packets, or for when to re-transmit a packet, for up to <i>timeout_ms</i> milli-seconds before returning. There are 2 special case <i>timeout_ms</i> values.</p>
 <pre>#define COAP_IO_WAIT    0
#define COAP_IO_NO_WAIT ((uint32_t)-1)</pre> <p>If <i>timeout_ms</i> is set to COAP_IO_WAIT, then <b>coap_io_process</b>() will block until the next internal action (e.g. packet retransmit) if any, or block until the next packet is received whichever is the sooner and do the necessary processing. If <i>timeout_ms</i> is set to COAP_IO_NO_WAIT, then <b>coap_io_process</b>() will return immediately after processing without waiting for any new input packets to arrive.</p>
<p><b>NOTE:</b> <b>coap_io_process</b>() should not be called from within a callback handler as defined using the coap_register_*_handler() as <b>coap_io_process</b>() will likely recursively call the same handler.</p>
<p>There are two methods of how to call <b>coap_io_process</b>().</p>

<p>1.Have <b>coap_io_process</b>() called from within a while() loop. Under idle conditions (no input traffic) <b>coap_io_process</b>() will then get called every <i>timeout_ms</i>, but more frequently if there is input / retransmission traffic.</p>

<p>2.Wait on the file descriptor returned by <b>coap_context_get_coap_fd</b>() using <b>select</b>(), <b>poll</b>() or an event returned by epoll_wait(). If <i>read</i> is available on the CoAP file descriptor, call <b>coap_io_process</b>() with <i>timeout_ms</i> set to COAP_IO_NO_WAIT.</p><p><b>NOTE</b>: This second method is only available for environments that support epoll (mostly Linux) with libcoap compiled to use <b>epoll</b> (the default) as libcoap will then be using <b>epoll</b> internally to process all the file descriptors of the different sessions.</p> <p>See EXAMPLES below.</p>
<p><b>Function: coap_io_prepare_epoll()</b></p>
<p>The <b>coap_io_prepare_epoll</b>() function for the specified <i>context</i> will iterate through the endpoints and sessions to transmit any triggered observer responses as well as handling any timed out packet re-transmissions. Returned, based on <i>now</i>, is the number of milli-secs needed to delay until the next time that <b>coap_io_prepare_epoll</b>() needs to get called. After this call an <b>epoll_wait</b>() should done.</p>
<p><b>Function: coap_io_do_epoll()</b></p>
<p>The <b>coap_io_do_epoll</b>() function for the specified <i>context</i> will iterate through the <i>nevents</i> of <i>events</i> returned by <b>epoll_wait</b>() and execute the appropriate low level i/o function to send / receive / process the packets. Where appropriate, structure information (endpoints, sessions etc.) is updated with the value of <i>now</i> in the lower level functions.</p>
<p><b>Function: coap_io_prepare_io()</b></p>
<p>The <b>coap_io_prepare_io</b>() function for the specified <i>context</i> will iterate through the endpoints and sessions to add all of sockets waiting for network traffic (COAP_SOCKET_WANT_* is set) found to <i>sockets</i> (limited by <i>max_sockets</i>) and updates <i>num_sockets</i> with the number of sockets found. Furthermore, any triggered observer responses are transmitted as well as handling any timed out packet re-transmissions. Returned, based on <i>now</i>, is the number of milli-secs needed to delay until the next time that <b>coap_io_prepare_io</b>() needs to get called. After this call a <b>select</b>() should done on all the file descriptors (COAP_WANT_READ for readfds etc.), and any that are returned active should set the appropriate COAP_SOCKET_CAN_* in the <i>sockets</i>.</p>
<p><b>Function: coap_io_do_io()</b></p>
<p>The <b>coap_io_do_io</b>() function for the specified <i>context</i> will iterate through the endpoints and sessions to find all of sockets that have COAP_SOCKET_CAN_* set and then execute the appropriate low level i/o function to send / receive / process the packets. Where appropriate, structure information (endpoints, sessions etc.) is updated with the value of <i>now</i> in the lower level functions.</p>
<p><b>Function: coap_io_process_with_fds()</b></p>
<p>The <b>coap_io_process_with_fds</b>() function is the same as <b>coap_process_io</b>() but supports additional select() style parameters <i>nfds</i>, <i>readfds</i>, <i>writefds</i> and <i>exceptfds</i>. This provides the ability to add in additional non libcoap FDs to test for in the internal select() call which can then tested after the return from coap_io_process_with_fds(). <i>readfds</i>, <i>writefds</i> and <i>exceptfds</i> can either point to a defined and pre-filled fd_set structure or NULL if not required. <i>nfds</i> needs to be set to the maximum FD to test for in <i>readfds</i>, <i>writefds</i> or <i>exceptfds</i> if any of them are set plus 1. If none of them are set, then <i>nfds</i> should be set to 0.</p>
<p><b>NOTE:</b> The additional parameters for <b>coap_io_process_with_fds</b>() are only used if there is no epoll support in libcoap. If there is epoll support, then <b>coap_context_get_coap_fd</b>() should be used and this returned FD along with other non libcoap FDs can separately be monitored using method 2 above.</p>
<p><b>Function: coap_context_get_coap_fd()</b></p>
<p>The <b>coap_context_get_coap_fd</b>() function obtains from the specified <i>context</i> a single file descriptor that can be monitored by a <b>select</b>() or as an event returned from a <b>epoll_wait</b>() call. This file descriptor will get updated with information (read, write etc. available) whenever any of the internal to libcoap file descriptors (sockets) change state.</p>
<p><b>Function: coap_io_pending()</b></p>
<p>The <b>coap_io_pending</b>() function checks to see if there are any outstanding i/o requests / responses associated with <i>context</i> as well as if Observe has been set up (client only) and large transfers are in process.</p>
<p><b>Function: coap_can_exit()</b></p>
<p>The <b>coap_can_exit</b>() function checks to see if there are any outstanding PDUs to transmit associated with <i>context</i> and returns 1 if there is nothing outstanding else 0. This function does not check that all requests transmitted have been responded to.</p> <h2>RETURN VALUES</h2>
<p><b>coap_io_process</b>() and <b>coap_io_process_with_fds</b>() return the time, in milli-seconds, that was spent in the function. If -1 is returned, there was an unexpected error.</p>
<p><b>coap_context_get_coap_fd</b>() returns a non-negative number as the file descriptor to monitor, or -1 if epoll is not configured in libcoap.</p>
<p><b>coap_io_prepare_io</b>() and <b>coap_io_prepare_epoll</b>() return the number of milli-seconds that need to be waited before the function should next be called.</p>
<p><b>coap_io_pending</b>() returns 1 if there is outstanding i/o else returns 0.</p>
<p><b>coap_can_exit</b>() returns 1 if there is nothing outstanding to transmit else returns 0.</p> <h2>EXAMPLES</h2>
<p><b>Method One - use coap_io_process()</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
int
main(int argc, char *argv[]) {
  coap_context_t *ctx = NULL;
  unsigned wait_ms;
  /* Remove (void) definition if variable is used */
  (void)argc;
  (void)argv;
  /* Initialize libcoap library */
  coap_startup();
  /* Create the libcoap context */
  ctx = coap_new_context(NULL);
  if (!ctx) {
    exit(1);
  }
  /* See coap_block(3) */
  coap_context_set_block_mode(ctx,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* Other Set up Code */
  wait_ms = COAP_RESOURCE_CHECK_TIME * 1000;
  while (1) {
    int result = coap_io_process(ctx, wait_ms);
    if (result &lt; 0) {
      /* There is an internal issue */
      break;
    }
    /* Do any other housekeeping */
  }
  coap_free_context(ctx);
  coap_cleanup();
  /* Do any other cleanup */
  exit(0);
}</pre> <p><b>Method One - coap_io_process_with_fds</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
int
main(int argc, char *argv[]) {
  coap_context_t *ctx = NULL;
  unsigned wait_ms;
  fd_set readfds;
  int nfds = 0;
  /* Remove (void) definition if variable is used */
  (void)argc;
  (void)argv;
  /* Initialize libcoap library */
  coap_startup();
  /* Create the libcoap context */
  ctx = coap_new_context(NULL);
  if (!ctx) {
    exit(1);
  }
  /* See coap_block(3) */
  coap_context_set_block_mode(ctx,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  FD_ZERO(&amp;readfds);
  /* Set up readfds and nfds to handle other non libcoap FDs */
  /* Other Set up Code */
  wait_ms = COAP_RESOURCE_CHECK_TIME * 1000;
  while (1) {
    int result = coap_io_process_with_fds(ctx, wait_ms, nfds, &amp;readfds, NULL, NULL);
    if (result &lt; 0) {
      /* There is an internal issue */
      break;
    }
    /* Check if set non libcoap FDs and process accordingly */
    /* Do any other housekeeping */
  }
  coap_free_context(ctx);
  coap_cleanup();
  /* Do any other cleanup */
  exit(0);
}</pre> <p><b>Method Two - select() based on monitorable file descriptor</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;errno.h&gt;
int
main(int argc, char *argv[]) {
  coap_context_t *ctx = NULL;
  int coap_fd;
  fd_set m_readfds;
  int nfds;
  /* Remove (void) definition if variable is used */
  (void)argc;
  (void)argv;
  /* Initialize libcoap library */
  coap_startup();
  /* Create the libcoap context */
  ctx = coap_new_context(NULL);
  if (!ctx) {
    exit(1);
  }
  /* See coap_block(3) */
  coap_context_set_block_mode(ctx,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  coap_fd = coap_context_get_coap_fd(ctx);
  if (coap_fd == -1) {
    /* epoll is not supported */
    exit(1);
  }
  FD_ZERO(&amp;m_readfds);
  FD_SET(coap_fd, &amp;m_readfds);
  nfds = coap_fd + 1;
  /* Other Set up Code */
  while (1) {
    fd_set readfds = m_readfds;
    int result;
    /* Wait until any i/o takes place */
    result = select(nfds, &amp;readfds, NULL, NULL, NULL);
    if (result == -1) {
      if (errno != EAGAIN) {
        coap_log_debug(&quot;select: %s (%d)\n&quot;, coap_socket_strerror(), errno);
        break;
      }
    }
    if (result &gt; 0) {
      if (FD_ISSET(coap_fd, &amp;readfds)) {
        result = coap_io_process(ctx, COAP_IO_NO_WAIT);
        if (result &lt; 0) {
          /* There is an internal issue */
          break;
        }
      }
    }
    /* Do any other housekeeping */
  }
  coap_free_context(ctx);
  coap_cleanup();
  /* Do any other cleanup */
  exit(0);
}</pre> <p><b>Method Two - epoll_wait() based on monitorable file descriptor</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;sys/epoll.h&gt;
#include &lt;errno.h&gt;
#define MAX_EVENTS 10
int
main(int argc, char *argv[]) {
  coap_context_t *ctx = NULL;
  int coap_fd;
  int epoll_fd;
  struct epoll_event ev;
  struct epoll_event events[MAX_EVENTS];
  int nevents;
  int i;
  /* Remove (void) definition if variable is used */
  (void)argc;
  (void)argv;
  /* Initialize libcoap library */
  coap_startup();
  /* Create the libcoap context */
  ctx = coap_new_context(NULL);
  if (!ctx) {
    exit(1);
  }
  /* See coap_block(3) */
  coap_context_set_block_mode(ctx,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  coap_fd = coap_context_get_coap_fd(ctx);
  if (coap_fd == -1) {
    exit(1);
  }
  epoll_fd = epoll_create1(0);
  if (epoll_fd == -1) {
    exit(2);
  }
  ev.events = EPOLLIN;
  ev.data.fd = coap_fd;
  if (epoll_ctl(epoll_fd, EPOLL_CTL_ADD, coap_fd, &amp;ev) == -1) {
    exit(3);
  }
  /* Other Set up Code */
  while (1) {
    int result;
    /* Wait until any i/o takes place */
    nevents = epoll_wait(epoll_fd, events, MAX_EVENTS, -1);
    if (nevents == -1) {
      if (errno != EAGAIN) {
        coap_log_debug(&quot;epoll_wait: %s (%d)\n&quot;, coap_socket_strerror(), errno);
        break;
      }
    }
    for (i = 0; i &lt; nevents; i++) {
      if (events[i].data.fd == coap_fd) {
        result = coap_io_process(ctx, COAP_IO_NO_WAIT);
        if (result &lt; 0) {
          /* There is an internal issue */
          break;
        }
      } else {
        /* Process other events */
      }
    }
    /* Do any other housekeeping */
  }
  if (epoll_ctl(epoll_fd, EPOLL_CTL_DEL, coap_fd, &amp;ev) == -1) {
    coap_log_debug(&quot;epoll_ctl: %s (%d)\n&quot;, coap_socket_strerror(), errno);
  }
  coap_free_context(ctx);
  coap_cleanup();
  /* Do any other cleanup */
  exit(0);
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_block</b>(3), <b>coap_context</b>(3), <b>coap_init</b>(3) and <b>coap_supported</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
