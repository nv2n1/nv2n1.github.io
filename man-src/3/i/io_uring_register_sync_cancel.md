---
title: "io_uring_register_sync_cancel(3)"
name: "io_uring_register_sync_cancel"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_sync_cancel/"
description: "io_uring_register_sync_cancel – issue a synchronous cancelation request"
---

<p>io_uring_register_sync_cancel – issue a synchronous cancelation request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_sync_cancel(struct io_uring *ring,
                                  struct io_uring_sync_cancel_reg *reg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_sync_cancel</b>(3) function performs a synchronous cancelation request based on the parameters specified in <i>reg .</i></p>
<p>The <i>reg</i> argument must be filled in with the appropriate information for the cancelation request. It looks as follows:</p>

<pre>struct io_uring_sync_cancel_reg {
    __u64 addr;
    __s32 fd;
    __u32 flags;
    struct __kernel_timespec timeout;
    __u8 opcode;
    __u8 pad[7];
    __u64 pad2[3];
};
</pre><p>The arguments largely mirror what the async prep functions support, see <b>io_uring_prep_cancel</b>(3) for details. Similarly, the return value is the same. The exception is the <i>timeout</i> argument, which can be used to limit the time that the kernel will wait for cancelations to be successful. If the <i>tv_sec</i> and <i>tv_nsec</i> values are set to anything but <b>-1UL ,</b> then they indicate a relative timeout upon which cancelations should be completed by.</p>
<p>The <i>pad</i> values must be zero filled.</p>
 <h2>RETURN VALUE</h2>
<p>See <b>io_uring_prep_cancel</b>(3) for details on the return value. If <i>timeout</i> is set to indicate a timeout, then <b>-ETIME</b> will be returned if exceeded. If an unknown value is set in the request, or if the pad values are not cleared to zero, then <i>-EINVAL</i> is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_prep_cancel</b>(3)</p>
