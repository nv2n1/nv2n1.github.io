---
title: "io_uring_register_napi(3)"
name: "io_uring_register_napi"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_napi/"
description: "io_uring_register_napi – register NAPI busy poll settings"
---

<p>io_uring_register_napi – register NAPI busy poll settings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_napi(struct io_uring *ring,
                           struct io_uring_napi *napi)
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_napi</b>(3) function registers the NAPI settings for subsequent operations. The NAPI settings are specified in the structure that is passed in the <i>napi</i> parameter. The structure consists of the napi timeout <i>busy_poll_to</i> (napi busy poll timeout in us) and <i>prefer_busy_poll</i>.</p>
<p>Registering a NAPI settings sets the mode when calling the function napi_busy_loop and corresponds to the SO_PREFER_BUSY_POLL socket option.</p>
<p>NAPI busy poll can reduce the network roundtrip time.</p>

 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_register_napi</b>(3) return 0. On failure they return <b>-errno</b>. It also updates the napi structure with the current values.</p>
