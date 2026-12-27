---
title: "io_uring_unregister_napi(3)"
name: "io_uring_unregister_napi"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_unregister_napi/"
description: "io_uring_unregister_napi – unregister NAPI busy poll settings"
---

<p>io_uring_unregister_napi – unregister NAPI busy poll settings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_unregister_napi(struct io_uring *ring,
                             struct io_uring_napi *napi)
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_unregister_napi</b>(3) function unregisters the NAPI busy poll settings for subsequent operations.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_unregister_napi</b>(3) return 0. On failure they return <b>-errno</b>. It also updates the napi structure with the current values.</p>
