---
title: "llapi_hsm_copytool_unregister(3)"
name: "llapi_hsm_copytool_unregister"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_hsm_copytool_unregister/"
description: "llapi_hsm_copytool_register, llapi_hsm_copytool_unregister, llapi_hsm_copytool_get_fd, llapi_hsm_copytool_recv, hai_first, hai_next – Lustre API copytool management"
---

<p>llapi_hsm_copytool_register, llapi_hsm_copytool_unregister, llapi_hsm_copytool_get_fd, llapi_hsm_copytool_recv, hai_first, hai_next – Lustre API copytool management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_hsm_copytool_register(struct hsm_copytool_private **priv,
                                const char *mnt, int archive_count,
                                int *archives, int rfd_flags);
int llapi_hsm_copytool_unregister(struct hsm_copytool_private **priv);
int llapi_hsm_copytool_get_fd(struct hsm_copytool_private *ct);
int llapi_hsm_copytool_recv(struct hsm_copytool_private *priv,
                            struct hsm_action_list **hal,
                            int *msgsize);
struct hsm_action_item *hai_first(struct hsm_action_list *hal);
struct hsm_action_item *hai_next(struct hsm_action_item *hai);</code></pre><h2>DESCRIPTION</h2>
<p>To receive HSM requests from a Lustre filesystem, a copytool application must register with Lustre by calling <b>llapi_hsm_copytool_register()</b>. The mountpoint of the Lustre filesystem to monitor is indicated by <i>mnt</i>. <i>archives</i> is an array with up to 32 elements indicating which archive IDs to register for. Each element is a number from 1 to 32. <i>archive_count</i> is the number of valid elements in the <i>archive</i> array. If an element in <i>archives</i> is 0, or if <i>archive_count</i> is 0, then all archives will be monitored. <i>rfd_flags</i> determines whether <b>llapi_hsm_copytool_recv</b> will be blocking, with 0, or non-blocking, with O_NONBLOCK.</p>
<p><b>llapi_hsm_copytool_register</b> returns <i>priv</i>, an opaque pointer that must be used with the other functions.</p>
<p><b>llapi_hsm_copytool_unregister</b> unregisters a copytool. <i>priv</i> is the opaque handle returned by <b>llapi_hsm_copytool_register</b>.</p>
<p><b>llapi_hsm_copytool_get_fd</b> returns the file descriptor used by the library to communicate with the kernel. This descriptor is only intended to be used with <b><a href="/docs/linux/man/2-select/">select</a></b>(2) or <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2). <i>rfd_flags</i> should have been set to O_NONBLOCK.</p>
<p>To receive the requests, the application has to call <b>llapi_hsm_copytool_recv</b>. When it returns 0, a message is available in <i>hal</i>, and its size in bytes is returned in <i>msgsize</i>. <i>hal</i> points to a buffer allocated by the Lustre library. It contains one or more HSM requests. This buffer is valid until the next call to <b>llapi_hsm_copytool_recv</b>.</p>
<p><i>hal</i> is composed of a header of type <b>struct hsm_action_list</b> followed by one or several HSM requests of type <b>struct hsm_action_item</b>:</p>
 <pre>struct hsm_action_list {
   __u32 hal_version;
   __u32 hal_count;         /* number of hai's to follow */
   __u64 hal_compound_id;   /* obsolete and may be ignored */
   __u64 hal_flags;
   __u32 hal_archive_id;    /* which archive backend */
   __u32 padding1;
   char hal_fsname[];       /* null-terminated name of filesystem */
};
struct hsm_action_item {
    __u32      hai_len;     /* valid size of this struct */
    __u32      hai_action;  /* hsm_copytool_action, but use known size */
    struct lu_fid hai_fid;     /* Lustre FID to operated on */
    struct lu_fid hai_dfid;    /* fid used for data access */
    struct hsm_extent hai_extent;  /* byte range to operate on */
    __u64      hai_cookie;  /* action cookie from coordinator */
    __u64      hai_gid;     /* grouplock id */
    char       hai_data[];  /* variable length */
};</pre> <p>To iterate through the requests, use <b>hai_first</b> to get the first request, then <b>hai_next</b>.</p> <h2>RETURN VALUE</h2>
<p><b>llapi_hsm_copytool_register</b> and <b>llapi_hsm_copytool_unregister</b> return 0 on success. On error, a negative errno is returned.</p>
<dl> 
<dt><b>llapi_hsm_copytool_get_fd</b></dt> 
<dd>returns the file descriptor associated with the register copytool. On error, a negative errno is returned.</dd>
</dl>
<p><b>llapi_hsm_copytool_recv</b> returns 0 when a message is available. If the copytool was set to non-blocking operation, -EAGAIN is immediately returned if no message is available. On error, a negative errno is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>An invalid value was passed, the copytool is not registered, ...</dd> 
<dt><b>-ESHUTDOWN</b></dt> 
<dd>The transport endpoint shutdown.</dd> 
<dt><b>-EPROTO</b></dt> 
<dd>Lustre protocol error.</dd> 
<dt><b>-EAGAIN</b></dt> 
<dd>No HSM message is available, and the copytool was set to not block on receives.</dd>
</dl> <h2>AUTHORS</h2>
<p>Frank Zago</p> <h2>AVAILABILITY</h2>
<p><b>llapi_hsm_copytool_register()</b>, <b>llapi_hsm_copytool_unregister()</b>, <b>llapi_hsm_copytool_get_fd()</b> and <b>llapi_hsm_copytool_recv()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.4.0. <b>hai_first()</b> and <b>hai_next()</b> are part of the <b>lustre</b>(7) user application interface library. <b>hai_first</b> was added in release 2.5.0. <b>hai_next was added in release 2.0.0.</b></p> <h2>SEE ALSO</h2>
<p><b>llapi_hsm_action_begin</b>(3), <b>llapi_hsm_action_end</b>(3), <b>llapi_hsm_action_get_dfid</b>(3), <b>llapi_hsm_action_get_fd</b>(3), <b>llapi_hsm_action_progress</b>(3), <b>lustreapi</b>(7)</p>
<p>See <i>lhsmtool_posix.c</i> in the Lustre sources for a use case of this API.</p>
