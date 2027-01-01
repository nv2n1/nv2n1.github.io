---
title: "ioctl_xfs_scrubv_metadata(2)"
name: "ioctl_xfs_scrubv_metadata"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_scrubv_metadata/"
description: "ioctl_xfs_scrubv_metadata – check a lot of XFS filesystem metadata"
---

<p>ioctl_xfs_scrubv_metadata – check a lot of XFS filesystem metadata</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int dest_fd, XFS_IOC_SCRUBV_METADATA, struct xfs_scrub_vec_head *arg);</code></pre><h2>DESCRIPTION</h2>
<p>This XFS ioctl asks the kernel driver to examine several pieces of filesystem metadata for errors or suboptimal metadata. Multiple scrub types can be invoked to target a single filesystem object. See <b>ioctl_xfs_scrub_metadata</b>(2) for a discussion of metadata validation, and documentation of the various <b>XFS_SCRUB_TYPE</b> and <b>XFS_SCRUB_FLAGS</b> values referenced below.</p>
<p>The types and location of the metadata to scrub are conveyed as a vector with a header of the following form:</p>

<pre>struct xfs_scrub_vec_head {
	__u64 svh_ino;
	__u32 svh_gen;
	__u32 svh_agno;
	__u32 svh_flags;
	__u16 svh_rest_us;
	__u16 svh_nr;
	__u64 svh_reserved;
	__u64 svh_vectors;
};</pre><p>The field <i>svh_ino</i>, <i>svh_gen</i>, and <i>svh_agno</i> correspond to the <i>sm_ino</i>, <i>sm_gen</i>, and <i>sm_agno</i> fields of the regular scrub ioctl. Exactly one filesystem object can be specified in a single call. The kernel will proceed with each vector in <i>svh_vectors</i> until progress is no longer possible.</p>
<p>The field <i>svh_rest_us</i> specifies an amount of time to pause between each scrub invocation to give the system a chance to process other requests.</p>
<p>The field <i>svh_nr</i> specifies the number of vectors in the <i>svh_vectors</i> array.</p>
<p>The field <i>svh_vectors</i> is a pointer to an array of <b>struct xfs_scrub_vec</b> structures.</p>

<p>The field <i>svh_reserved</i> must be zero.</p>
<p>Each vector has the following form:</p>

<pre>struct xfs_scrub_vec {
	__u32 sv_type;
	__u32 sv_flags;
	__s32 sv_ret;
	__u32 sv_reserved;
};</pre>
<p>The fields <i>sv_type</i> and <i>sv_flags</i> indicate the type of metadata to check and the behavioral changes that userspace will permit of the kernel. The <i>sv_flags</i> field will be updated upon completion of the scrub call. See the documentation of <b>XFS_SCRUB_TYPE_*</b> and <b>XFS_SCRUB_[IO]FLAG_*</b> values in <b>ioctl_xfs_scrub_metadata</b>(2) for a detailed description of their purpose.</p>

<p>If a vector's <i>sv_type</i> field is set to the value <b>XFS_SCRUB_TYPE_BARRIER</b>, the kernel will stop processing vectors and return to userspace if a scrubber flags corruption by setting one of the <b>XFS_SCRUB_OFLAG_*</b> values in <i>sv_flags</i> or returns an operation error in <i>sv_ret</i>. Otherwise, the kernel returns only after processing all vectors.</p>
<p>The <i>sv_ret</i> field is set to the return value of the scrub function. See the RETURN VALUE section of the <b>ioctl_xfs_scrub_metadata</b>(2) manual page for more information.</p>
<p>The <b>sv_reserved</b> field must be zero.</p>
 <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>One or more of the arguments specified is invalid.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was not sufficient memory to perform the scrub or repair operation.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>A memory fault was encountered while reading or writing the vector.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>NOTES</h2>
<p>These operations may block other filesystem operations for a long time. A calling process can stop the operation by being sent a fatal signal, but non-fatal signals are blocked.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) <b>ioctl_xfs_scrub_metadata</b>(2) <b><a href="/docs/linux/man/8-xfs_scrub/">xfs_scrub</a></b>(8) <b><a href="/docs/linux/man/8-xfs_repair/">xfs_repair</a></b>(8)</p>
