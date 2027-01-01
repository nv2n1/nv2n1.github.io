---
title: "llapi_group_unlock(3)"
name: "llapi_group_unlock"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_group_unlock/"
description: "llapi_group_lock, llapi_group_unlock, llapi_group_lock64, llapi_group_unlock64 – get and put a Lustre group lock."
---

<p>llapi_group_lock, llapi_group_unlock, llapi_group_lock64, llapi_group_unlock64 – get and put a Lustre group lock.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_group_lock(int fd, int gid);
int llapi_group_lock64(int fd, __u64 gid);
int llapi_group_unlock(int fd, int gid);
int llapi_group_unlock64(int fd, __u64 gid);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>llapi_group_lock()</b> and <b>llapi_group_lock64()</b> take a group lock on the file descriptor <i>fd</i> with group identifier <i>gid</i> (int or __u64 type) .</p>
<p>The functions <b>llapi_group_unlock()</b> and <b>llapi_group_unlock64()</b> release a group lock identified by group identifier <i>gid</i> (int or __u64 type) on the file descriptor <i>fd</i>.</p>
<p>The group lock is a whole file lock that blocks concurrent I/O originating from descriptors that have not been locked. Multiple processes can acquire a lock by specifying the same group identifier.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_group_lock(),</b> <b>llapi_group_lock64(),</b> <b>llapi_group_unlock()</b> and <b>llapi_group_unlock64()</b> return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>-ENOTTY</b></dt> 
<dd><i>fd</i> does not describe an object suitable for this request.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd><i>fd</i> is already group locked with a different group identifier.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_group_lock()</b>, <b>llapi_group_unlock()</b>, <b>llapi_group_lock64()</b> and <b>llapi_group_unlock64()</b> are part of the <b>lustre</b>(7) user application interface library. <b>llapi_group_lock</b> and <b>llapi_group_unlock</b> were added in releease 2.7.0. <b>llapi_group_lock64</b> and <b>llapi_group_unlock64</b> were added in release 2.15.0.</p> <h2>SEE ALSO</h2>
<p><b>lustreapi</b>(7)</p>
