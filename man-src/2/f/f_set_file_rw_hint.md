---
title: "F_SET_FILE_RW_HINT(2)"
name: "f_set_file_rw_hint"
section: "2"
letter: "f"
url: "/docs/linux/man/2-f_set_file_rw_hint/"
description: "F_GET_RW_HINT, F_SET_RW_HINT, F_GET_FILE_RW_HINT, F_SET_FILE_RW_HINT – get/set file read/write hints"
---

<p>F_GET_RW_HINT, F_SET_RW_HINT, F_GET_FILE_RW_HINT, F_SET_FILE_RW_HINT – get/set file read/write hints</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int fcntl(int fd, F_GET_RW_HINT, uint64_t *arg);
int fcntl(int fd, F_SET_RW_HINT, uint64_t *arg);
int fcntl(int fd, F_GET_FILE_RW_HINT, uint64_t *arg);
int fcntl(int fd, F_GET_FILE_RW_HINT, uint64_t *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Write lifetime hints can be used to inform the kernel about the relative expected lifetime of writes on a given inode or via a particular open file description. (See <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for an explanation of open file descriptions.) In this context, the term &quot;write lifetime&quot; means the expected time the data will live on media, before being overwritten or erased.</p>
<p>An application may use the different hint values specified below to separate writes into different write classes, so that multiple users or applications running on a single storage back-end can aggregate their I/O patterns in a consistent manner. However, there are no functional semantics implied by these flags, and different I/O classes can use the write lifetime hints in arbitrary ways, so long as the hints are used consistently.</p>
<p>The following operations can be applied to the file descriptor, <i>fd</i>:</p>
<dl> 
<dt><b>F_GET_RW_HINT</b></dt> 
<dd>Returns the value of the read/write hint associated with the underlying inode referred to by <i>fd</i>.</dd> 
<dt><b>F_SET_RW_HINT</b></dt> 
<dd>Sets the read/write hint value associated with the underlying inode referred to by <i>fd</i>. This hint persists until either it is explicitly modified or the underlying filesystem is unmounted.</dd> 
<dt><b>F_GET_FILE_RW_HINT</b></dt> 
<dd>Returns the value of the read/write hint associated with the open file description referred to by <i>fd</i>.</dd> 
<dt><b>F_SET_FILE_RW_HINT</b></dt> 
<dd>Sets the read/write hint value associated with the open file description referred to by <i>fd</i>.</dd>
</dl>
<p>If an open file description has not been assigned a read/write hint, then it shall use the value assigned to the inode, if any.</p>
<p>The following read/write hints are supported:</p>
<dl> 
<dt><b>RWH_WRITE_LIFE_NOT_SET</b></dt> 
<dd>No specific hint has been set. This is the default value.</dd> 
<dt><b>RWH_WRITE_LIFE_NONE</b></dt> 
<dd>No specific write lifetime is associated with this file or inode.</dd> 
<dt><b>RWH_WRITE_LIFE_SHORT</b></dt> 
<dd>Data written to this inode or via this open file description is expected to have a short lifetime.</dd> 
<dt><b>RWH_WRITE_LIFE_MEDIUM</b></dt> 
<dd>Data written to this inode or via this open file description is expected to have a lifetime longer than data written with <b>RWH_WRITE_LIFE_SHORT</b>.</dd> 
<dt><b>RWH_WRITE_LIFE_LONG</b></dt> 
<dd>Data written to this inode or via this open file description is expected to have a lifetime longer than data written with <b>RWH_WRITE_LIFE_MEDIUM</b>.</dd> 
<dt><b>RWH_WRITE_LIFE_EXTREME</b></dt> 
<dd>Data written to this inode or via this open file description is expected to have a lifetime longer than data written with <b>RWH_WRITE_LIFE_LONG</b>.</dd>
</dl>
<p>All the write-specific hints are relative to each other, and no individual absolute meaning should be attributed to them.</p> <h2>RETURN VALUE</h2>
<p>Zero.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.13.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p>
