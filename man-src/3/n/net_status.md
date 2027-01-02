---
title: "NET_Status(3)"
name: "net_status"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_status/"
description: "NET_Status – A tri-state for asynchronous operations."
---

<p>NET_Status – A tri-state for asynchronous operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
typedef enum NET_Status
{
    NET_FAILURE = -1,  /**&lt; Async operation complete, result was failure. */
    NET_WAITING = 0,   /**&lt; Async operation is still in progress, check again later. */
    NET_SUCCESS = 1    /**&lt; Async operation complete, result was success. */
} NET_Status;</code></pre><h2>DESCRIPTION</h2>
<p>Lots of tasks in SDL_net are asynchronous, as they can't complete until data passes over a network at some murky future point in time.</p>
<p>This includes sending data over a stream socket, resolving a hostname, connecting to a remote system, and other tasks.</p>
<p>The library never blocks on tasks that take time to complete, with the exception of functions named &quot;Wait&quot;, which are intended to do nothing but block until a task completes. Functions that are attempting to do something that might block, or are querying the status of a task in-progress, will return a <b>NET_Status</b>, so an app can see if a task completed, and its final outcome.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL_net 3.0.0.</p>
