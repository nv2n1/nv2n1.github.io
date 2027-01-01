---
title: "llapi_ladvise(3)"
name: "llapi_ladvise"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_ladvise/"
description: "llapi_ladvise – give IO advice/hints on a Lustre file to the server"
---

<p>llapi_ladvise – give IO advice/hints on a Lustre file to the server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_ladvise(int fd, unsigned long long flags,
                  int num_advise,
                  struct llapi_lu_ladvise *ladvise);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_ladvise()</b> passes an array of <i>num_advise</i> I/O hints (up to a maximum of <b>LAH_COUNT_MAX</b> items) in <i>ladvise</i> for the file descriptor <i>fd</i> from an application to one or more Lustre servers. Optionally, <i>flags</i> can modify how the advice will be processed via bitwise-or'd values:</p>
<dl> 
<dt><b>LF_ASYNC</b></dt> 
<dd>Client returns to userspace immediately after submitting ladvise RPCs, leaving server threads to handle the advices asynchronously.</dd> 
<dt><b>LF_UNSET</b></dt> 
<dd>Unset/clear a previous advice (Currently only supports LU_ADVISE_LOCKNOEXPAND).</dd>
</dl>
<p>Each of the <i>ladvise</i> elements is an <b>llapi_lu_ladvise</b> structure, which contains the following fields:</p>
 <pre>struct llapi_lu_ladvise {
	__u16 lla_advice;	/* advice type */
	__u16 lla_value1;	/* values for different advice types */
	__u32 lla_value2;
	__u64 lla_start;	/* first byte of extent for advice */
	__u64 lla_end;		/* last byte of extent for advice */
	__u32 lla_value3;
	__u32 lla_value4;
};</pre> <dl> 
<dt><i>lla_advice</i></dt> 
<dd>specifies the advice for the given file range, currently one of:</dd> 
<dt><b>LU_LADVISE_WILLREAD</b></dt> 
<dd>Prefetch data into server cache using optimum I/O size for the server.</dd> 
<dt><b>LU_LADVISE_DONTNEED</b></dt> 
<dd>Clean cached data for the specified file range(s) on the server.</dd> 
<dt><b>LU_LADVISE_LOCKAHEAD</b></dt> 
<dd>Request an LDLM extent lock of the given mode on the given byte range.</dd> 
<dt><b>LU_LADVISE_NOEXPAND</b></dt> 
<dd>Disable extent lock expansion behavior for I/O to this file descriptor.</dd> 
<dt><i>lla_start</i></dt> 
<dd>is the offset in bytes for the start of this advice.</dd> 
<dt><i>lla_end</i></dt> 
<dd>is the offset in bytes (non-inclusive) for the end of this advice.</dd> 
<dt><i>lla_value1</i>,<i> lla_value2</i>,<i> lla_value3</i>,<i> lla_value4</i></dt> 
<dd>additional arguments for future advice types and should be set to zero if not explicitly required for a given advice type. Advice-specific names for these fields follow.</dd> 
<dt><i>lla_lockahead_mode</i></dt> 
<dd>When using LU_ADVISE_LOCKAHEAD, the 'lla_value1' field is used to communicate the requested lock mode, and can be referred to as lla_lockahead_mode.</dd> 
<dt><i>lla_peradvice_flags</i></dt> 
<dd>When using advices which support them, the 'lla_value2' field is used to communicate per-advice flags and can be referred to as lla_peradvice_flags. Both LF_ASYNC and LF_UNSET are supported as peradvice flags.</dd> 
<dt><i>lla_lockahead_result</i></dt> 
<dd>When using LU_ADVISE_LOCKAHEAD, the 'lla_value3' field is used to communicate the result of the request, and can be referred to as lla_lockahead_result.</dd>
</dl>
<p><b>llapi_ladvise()</b> forwards the advice to Lustre servers without guaranteeing how and when servers will react to the advice. Actions may or may not be triggered when the advices are received, depending on the type of the advice as well as the real-time decision of the affected server-side components.</p>
<p>Typical usage of <b>llapi_ladvise()</b> is to enable applications and users (via <b>lfs ladvise</b>(1)) with external knowledge about application I/O patterns to intervene in server-side I/O handling. For example, if a group of different clients are doing small random reads of a file, prefetching pages into OSS cache with big linear reads before the random IO is a net benefit. Fetching that data into each client cache with <b>fadvise()</b> may not be, due to much more data being sent to the clients.</p>
<p>LU_LADVISE_LOCKAHEAD merits a special comment. While it is possible and encouraged to use it directly in your application to avoid lock contention (primarily for writing to a single file from multiple clients), it will also be available in the MPI-I/O / MPICH library from ANL for use with the i/o aggregation mode of that library. This is intended (eventually) to be the primary way this feature is used.</p>
<p>While conceptually similar to the <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2) and Linux <b><a href="/docs/linux/man/2-fadvise/">fadvise</a></b>(2) system calls, the main difference of <b>llapi_ladvise()</b> is that <b>fadvise()</b>/<b>posix_fadvise()</b> are client side mechanisms that do not pass advice to the filesystem, while <b>llapi_ladvise()</b> sends advice or hints to one or more Lustre servers on which the file is stored. In some cases it may be desirable to use both interfaces.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_ladvise()</b> return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>memory region pointed by <i>ladvise</i> is not properly mapped.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Advice type is not supported. Before Lustre 2.16, the NFS-specific error code was returned, but this does not print a useful error string.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_ladvise()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.9.0</p> <h2>SEE ALSO</h2>
<p><b>lfs-ladvise</b>(1), <b>lustreapi</b>(7)</p>
