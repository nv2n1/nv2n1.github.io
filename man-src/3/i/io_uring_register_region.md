---
title: "io_uring_register_region(3)"
name: "io_uring_register_region"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_region/"
description: "io_uring_register_region – register a memory region"
---

<p>io_uring_register_region – register a memory region</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_region(struct io_uring *ring,
                             struct io_uring_mem_region_reg *reg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_region</b>(3) function registers a memory region to io_uring. Upon successful completion, the memory region may then be used, for example, to pass waiting parameters to the <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2) system call in a more efficient manner as it avoids copying wait related data for each wait event. The <i>ring</i> argument should point to the ring in question, and the <i>reg</i> argument should be a pointer to a <b>struct io_uring_mem_region_reg .</b></p>
<p>The <i>reg</i> argument must be filled in with the appropriate information. It looks as follows:</p>

<pre>struct io_uring_mem_region_reg {
    __u64 region_uptr;
    __u64 flags;
    __u64 __resv[2];
};
</pre><p>The <i>region_uptr</i> field must contain a pointer to an appropriately filled <b>struct io_uring_region_desc.</b></p>
<p>The <i>flags</i> field must contain a bitmask of the following values:</p>
<dl> 
<dt><b>IORING_MEM_REGION_REG_WAIT_ARG</b></dt> 
<dd>allows use of the region to pass waiting parameters to the <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2) system call. If set, the registration is only allowed while the ring is in a disabled mode. See <b>IORING_SETUP_R_DISABLED.</b></dd>
</dl>
<p>The __resv fields must be filled with zeroes.</p>

<p><b>struct io_uring_region_desc</b> is defined as following:</p>

<pre>struct io_uring_region_desc {
    __u64 user_addr;
    __u64 size;
    __u32 flags;
    __u32 id;
    __u64 mmap_offset;
    __u64 __resv[4];
};
</pre>
<p>The <i>user_addr</i> field must contain a pointer to the memory the user wants to register. It's valid only if <b>IORING_MEM_REGION_TYPE_USER</b> is set, and should be zero otherwise.</p>

<p>The <i>size</i> field should contain the size of the region.</p>
<p>The <i>flags</i> field must contain a bitmask of the following values:</p>
<dl> 
<dt><b>IORING_MEM_REGION_TYPE_USER</b></dt> 
<dd>tells the kernel to use memory specified by the <i>user_addr</i> field. If not set, the kernel will allocate memory for the region, which can then be mapped into the user space.  </dd>
</dl>
<p>On successful registration of a region with kernel provided memory, the <i>mmap_offset</i> field will contain an offset that can be passed to the <b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b> system call to map the region into the user space.</p>
<p>The <i>id</i> field is reserved and must be set to zero.</p>
<p>The <i>__resv</i> fields must be filled with zeroes.</p>
<p>Available since kernel 6.13.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_register_region</b>(3) returns 0. On failure it returns <b>-errno</b>.</p>
