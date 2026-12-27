---
title: "io_uring_register_zcrx_ctrl(3)"
name: "io_uring_register_zcrx_ctrl"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_zcrx_ctrl/"
description: "io_uring_register_zcrx_ctrl – perform control operations on a zero-copy receive context"
---

<p>io_uring_register_zcrx_ctrl – perform control operations on a zero-copy receive context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_zcrx_ctrl(struct io_uring *ring,
                                struct zcrx_ctrl *ctrl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_zcrx_ctrl</b>(3) function performs control operations on a previously registered zero-copy receive context. See <b>io_uring_register_ifq</b>(3) for details on registering a zero-copy receive context.</p>
<p>The <i>ctrl</i> argument must point to a <i>struct zcrx_ctrl</i> structure that describes the control operation to perform:</p>

<pre>struct zcrx_ctrl {
    __u32 zcrx_id;
    __u32 op;
    __u64 __resv[2];
    union {
        struct zcrx_ctrl_export     zc_export;
        struct zcrx_ctrl_flush_rq   zc_flush;
    };
};
</pre><p>The <i>zcrx_id</i> field must be set to the ID of the zero-copy receive context returned from <b>io_uring_register_ifq</b>(3). The <i>op</i> field specifies the control operation to perform and can be one of:</p>

<dl> 
<dt><b>ZCRX_CTRL_FLUSH_RQ</b></dt> 
<dd>Flushes pending buffers from the refill queue. Uses the <i>zc_flush</i> member of the union.  </dd> 
<dt><b>ZCRX_CTRL_EXPORT</b></dt> 
<dd>Exports the zero-copy receive context for use by other rings. Uses the <i>zc_export</i> member of the union. Upon successful export, the <i>zcrx_fd</i> field in <i>zc_export</i> will contain the file descriptor that can be used to share this context with other io_uring instances.  </dd>
</dl>
<p>The reserved <i>__resv</i> fields must be cleared to zero.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned.</p>
 <h2>NOTES</h2>
<p>This function is available since Linux kernel 6.15.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b>io_uring_register_ifq</b>(3)</p>
