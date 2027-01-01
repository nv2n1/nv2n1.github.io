---
title: "ioctl_xfs_getparents(2)"
name: "ioctl_xfs_getparents"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_getparents/"
description: "ioctl_xfs_getparents – query XFS directory parent information"
---

<p>ioctl_xfs_getparents – query XFS directory parent information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_GETPARENTS, struct xfs_getparents *arg);
int ioctl(int fd, XFS_IOC_GETPARENTS_BY_HANDLE, struct xfs_getparents_by_handle *arg);</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to retrieve the directory parent pointers of either the currently opened file or a file handle. Parent pointers point upwards in the directory tree from a child file towards a parent directories. Each entry in a parent directory must have a corresponding parent pointer in the child.</p>
<p>Calling programs should allocate a large memory buffer and initialize a header of the following form:</p>

<pre>struct xfs_getparents {
	struct xfs_attrlist_cursor  gp_cursor;
	__u16                       gp_iflags;
	__u16                       gp_oflags;
	__u32                       gp_bufsize;
	__u64                       __pad;
	__u64                       gp_buffer;
};
struct xfs_getparents_by_handle {
	struct xfs_handle           gph_handle;
	struct xfs_getparents       gph_request;
};</pre>
<p>The field <i>gp_cursor</i> tracks the progress of iterating through the parent pointers. Calling programs must initialize this to zero before the first system call and must not touch it after that.</p>

<p>The field <i>gp_iflags</i> control the behavior of the query operation and provide more information about the outcome of the operation. There are no input flags currently defined; this field must be zero.</p>

<p>The field <i>gp_oflags</i> contains information about the query itself. Possibly output flags are:</p> <dl> 
<dt><b>XFS_GETPARENTS_OFLAG_ROOT</b></dt> 
<dd>The file queried was the root directory.</dd> 
<dt><b>XFS_GETPARENTS_OFLAG_DONE</b></dt> 
<dd>There are no more parent pointers to query.</dd>
</dl> 
<p>The field <i>__pad</i> must be zero.</p>

<p>The field <i>gp_bufsize</i> should be set to the size of the buffer, in bytes.</p>

<p>The field <i>gp_buffer</i> should point to an output buffer for the parent pointer records.</p>
<p>Parent pointer records are returned in the following form:</p>

<pre>struct xfs_getparents_rec {
	struct xfs_handle           gpr_parent;
	__u16                       gpr_reclen;
	char                        gpr_name[];
};</pre>
<p>The field <i>gpr_parent</i> is a file handle that can be used to open the parent directory.</p>

<p>The field <i>gpr_reclen</i> will be set to the number of bytes used by this parent record.</p>

<p>The array <i>gpr_name</i> will be set to a NULL-terminated byte sequence representing the filename stored in the parent pointer. If the name is a zero-length string, the file queried has no parents.</p>
 <h2>SAMPLE PROGRAM</h2>
<p>Calling programs should allocate a large memory buffer, initialize the head structure to zeroes, set gp_bufsize to the size of the buffer, and call the ioctl. The XFS_GETPARENTS_OFLAG_DONE flag will be set in gp_flags when there are no more parent pointers to be read. The below code is an example of XFS_IOC_GETPARENTS usage:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;errno.h&gt;
#include &lt;xfs/linux.h&gt;
#include &lt;xfs/xfs.h&gt;
#include &lt;xfs/xfs_types.h&gt;
#include &lt;xfs/xfs_fs.h&gt;
int main() {
	struct xfs_getparents gp = { };
	struct xfs_getparents_rec *gpr;
	int error, fd;
	gp.gp_buffer = (uintptr_t)malloc(65536);
	if (!gp.gp_buffer) {
		perror(&quot;malloc&quot;);
		return 1;
	}
	gp-&gt;gp_bufsize = 65536;
	fd = open(&quot;/mnt/test/foo.txt&quot;, O_RDONLY | O_CREAT);
	if (fd  == -1)
		return errno;
	do {
		error = ioctl(fd, XFS_IOC_GETPARENTS, gp);
		if (error)
			return error;
		for (gpr = xfs_getparents_first_rec(&amp;gp);
		     gpr != NULL;
		     gpr = xfs_getparents_next_rec(&amp;gp, gpr)) {
			if (gpr-&gt;gpr_name[0] == 0)
				break;
			printf(&quot;inode		= %llu\n&quot;,
					gpr-&gt;gpr_parent.ha_fid.fid_ino);
			printf(&quot;generation	= %u\n&quot;,
					gpr-&gt;gpr_parent.ha_fid.fid_gen);
			printf(&quot;name		= \&quot;%s\&quot;\n\n&quot;,
					gpr-&gt;gpr_name);
		}
	} while (!(gp.gp_flags &amp; XFS_GETPARENTS_OFLAG_DONE));
	return 0;
}</pre>
 <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EFSBADCRC</b></dt> 
<dd>Metadata checksum validation failed while performing the query.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Metadata corruption was encountered while performing the query.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One or more of the arguments specified is invalid.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>The record buffer was not large enough to store even a single record.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough memory to retrieve parent pointers.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Repairs of the requested metadata object are not supported.</dd> 
<dt><b>EROFS</b></dt> 
<dd>Filesystem is read-only and a repair was requested.</dd> 
<dt><b>ESHUTDOWN</b></dt> 
<dd>Filesystem is shut down due to previous errors.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error was encountered while performing the query.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
