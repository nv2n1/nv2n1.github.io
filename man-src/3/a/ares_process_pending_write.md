---
title: "ares_process_pending_write(3)"
name: "ares_process_pending_write"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_process_pending_write/"
description: "ares_set_pending_write_cb, ares_process_pending_write – Function for setting a callback which is triggered when there is potential pending data which needs to be written."
---

<p>ares_set_pending_write_cb, ares_process_pending_write – Function for setting a callback which is triggered when there is potential pending data which needs to be written.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef void (*ares_pending_write_cb)(void *data);
void ares_set_pending_write_cb(
  ares_channel_t        *channel,
  ares_pending_write_cb  callback,
  void                  *user_data);
void ares_process_pending_write(ares_channel_t *channel);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_set_pending_write_cb(3)</b> function sets a callback function <i>callback</i> in the given ares channel handle <i>channel</i> that is invoked whenever there is new pending TCP data to be written. Since TCP is stream based, if there are multiple queries being enqueued back to back they can be sent as one large buffer. Normally a <b><a href="/docs/linux/man/2-send/">send</a>(2)</b> syscall operation would be triggered for each query.</p>
<p>When setting this callback, an event will be triggered when data is buffered, but not written. This event is used to wake the caller's event loop which should call <b>ares_process_pending_write(3)</b> using the channel associated with the callback. Each time the callback is triggered must result in a call to <b>ares_process_pending_write(3)</b> from the caller's event loop otherwise stalls and timeouts may occur. The callback <b>must not</b> call <b>ares_process_pending_write(3)</b> directly as otherwise it would invalidate any advantage of this use-case.</p>
<p>This is considered an optimization, especially when using TLS-based connections which add additional overhead to the data stream. Due to the asyncronous nature of c-ares, there is no way to identify when a caller may be finished enqueuing queries via any of the possible public API calls such as <b>ares_getaddrinfo(3)</b> or <b>ares_search_dnsrec(3)</b>, so this is an enhancement to try to group query send operations together and will rely on the singaling latency involved in waking the user's event loop.</p>
<p>If no callback is set, data will be written immediately to the socket, thus bypassing this optimization.</p>
<p>This option cannot be used with <i>ARES_OPT_EVENT_THREAD</i> passed to <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b> since the user has no event loop. This optimization is automatically enabled when using the Event Thread as it sets the callback for its own internal signaling.</p>
 <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.34.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3)</p>
