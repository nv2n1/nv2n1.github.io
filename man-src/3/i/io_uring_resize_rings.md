---
title: "io_uring_resize_rings(3)"
name: "io_uring_resize_rings"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_resize_rings/"
description: "io_uring_resize_rings – resize the SQ and CQ rings"
---

<p>io_uring_resize_rings – resize the SQ and CQ rings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_resize_rings(struct io_uring *ring,
                          struct io_uring_params *p);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_resize_rings</b>(3) function performs resizes the SQ and/or CQ ring associated with <i>ring</i> by the parameters specified in <i>p .</i></p>
<p>The <i>p</i> argument must be filled in with the appropriate information for the resize operations, most notably the <i>sq_entries</i> and <i>cq_entries</i> fields must be filled out. The <i>flags</i> field can also be set, see below for potential values that may be used with a resize operation.</p>
<p>It's fairly uncommon to need to resize the SQ ring, but not that uncommon that the CQ ring would need resizing. For networked workloads, it can be hard to appropriately size the CQ ring upfront, as it's not always known what load a given ring will see. If overflow conditions are seen for the CQ ring, then resizing it larger may be a good idea.</p>
<p>When a ring is resized, any pending SQ or CQ entries are copied along the way. It is not legal to resize a CQ ring that is in an overflow condition, and attempting to do so will fail.</p>
<p>Currently doesn't support resizing rings setup with <b>IORING_SETUP_NO_MMAP .</b> This is purely a liburing limitation, the kernel does support it.</p>
<p>Also note that ring resizing is currently only supported on rings setup with <b>IORING_SETUP_DEFER_TASKRUN .</b> Attempting to resize differently configured rings will result in an <b>-EINVAL</b> error.</p>
<p>Valid flags in <i>flags</i>:</p>
<dl> 
<dt><b>IORING_SETUP_CQSIZE</b></dt> 
<dd>If this isn't set, then the CQ ring size is set based on the specified SQ ring size. The default is twice as many CQ ring entries as there are SQ ring entries. If set, then <i>cq_entries</i> will be used to size the CQ ring.</dd> 
<dt><b>IORING_SETUP_CLAMP</b></dt> 
<dd>If set, then SQ and CQ ring entries are clamped to the maximum allowable size, if they exceed that. If not set, setting sizes too large will cause the operation to fail.</dd>
</dl>
<p>Other flags are inherited from the way the ring was setup, that includes flags like <b>IORING_SETUP_NO_SQARRAY ,</b> <b>IORING_SETUP_SQE128 ,</b> <b>IORING_SETUP_CQE32 ,</b> and <b>IORING_SETUP_NO_MMAP .</b></p>
<p>Other fields in <i>p</i> should be cleared to zero.</p>
<p>Available since kernel 6.13.</p>
<p>Also see <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2) for a detailed description of the setup flags.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success, and &lt; 0 on failure. Potential common failure cases:</p>
<dl> 
<dt><b>-EEXIST</b></dt> 
<dd>Attempting to resize a ring setup with <b>IORING_SETUP_SINGLE_ISSUER</b> and the resizing task is different from the one that created/enabled the ring.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Copying of <i>p</i> was unsuccessful.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>Invalid flags were specified for the operation</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>Attempt to resize a ring not setup with <b>IORING_SETUP_DEFER_TASKRUN</b>.</dd> 
<dt><b>-EOVERFLOW</b></dt> 
<dd>The values specified for SQ or CQ entries would cause an overflow.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2)</p>
