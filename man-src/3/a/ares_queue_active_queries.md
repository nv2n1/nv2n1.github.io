---
title: "ares_queue_active_queries(3)"
name: "ares_queue_active_queries"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_queue_active_queries/"
description: "ares_queue_wait_empty, ares_queue_active_queries – Functions for checking the c-ares queue status"
---

<p>ares_queue_wait_empty, ares_queue_active_queries – Functions for checking the c-ares queue status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
size_t ares_queue_active_queries(const ares_channel_t *channel);
ares_status_t ares_queue_wait_empty(ares_channel_t *channel,
                                    int timeout_ms);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_queue_active_queries(3)</b> function retrieves the total number of active queries pending answers from servers. Some c-ares requests may spawn multiple queries, such as <i>ares_getaddrinfo(3)</i> when using <i>AF_UNSPEC</i>, which will be reflected in this number. The <b>channel</b> parameter must be set to an initialized channel.</p>
<p>The <b>ares_queue_wait_empty(3)</b> function blocks until notified that there are no longer any queries in queue, or the specified timeout has expired. The <b>channel</b> parameter must be set to an initialized channel. The <b>timeout_ms</b> parameter is the number of milliseconds to wait for the queue to be empty or -1 for Infinite.</p>
 <h2>RETURN VALUES</h2>
<p><i>ares_queue_active_queries(3)</i> returns the active query count.</p>
<p><i>ares_queue_wait_empty(3)</i> can return any of the following values:</p>
<dl> 
<dt><b>ARES_ENOTIMP</b></dt> 
<dd>if not built with threading support</dd> 
<dt><b>ARES_ETIMEOUT</b></dt> 
<dd>if requested timeout expired</dd> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>when queue is empty.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.27.0, and requires the c-ares library to be built with threading support.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b>ares_threadsafety</b>(3)</p>
