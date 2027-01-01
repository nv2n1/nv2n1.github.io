---
title: "ioctl_xfs_getbmapa(2)"
name: "ioctl_xfs_getbmapa"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_getbmapa/"
description: "ioctl_xfs_getbmapx – query extent information for an open file"
---

<p>ioctl_xfs_getbmapx – query extent information for an open file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_GETBMAP, struct getbmap *arg);
int ioctl(int fd, XFS_IOC_GETBMAPA, struct getbmap *arg);
int ioctl(int fd, XFS_IOC_GETBMAPX, struct getbmapx *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Get the block map for a segment of a file in an XFS file system. The mapping information is conveyed via an array of structures of the following form:</p>

<pre>struct getbmap {
	__s64   bmv_offset;
	__s64   bmv_block;
	__s64   bmv_length;
	__s32   bmv_count;
	__s32   bmv_entries;
};</pre><p>The <b>XFS_IOC_GETBMAPX</b> ioctl uses a larger version of that structure:</p>

<pre>struct getbmapx {
	__s64   bmv_offset;
	__s64   bmv_block;
	__s64   bmv_length;
	__s32   bmv_count;
	__s32   bmv_entries;
	__s32   bmv_iflags;
	__s32   bmv_oflags;
	__s32   bmv_unused1;
	__s32   bmv_unused2;
};</pre><p>All sizes and offsets in the structure are in units of 512 bytes.</p>
<p>The first structure in the array is a header and the remaining structures in the array contain block map information on return. The header controls iterative calls to the command and should be filled out as follows:</p>
<dl> 
<dt><i>bmv_offset</i></dt> 
<dd>The file offset of the area of interest in the file.</dd> 
<dt><i>bmv_length</i></dt> 
<dd>The length of the area of interest in the file. If this value is set to -1, the length of the interesting area is the rest of the file.</dd> 
<dt><i>bmv_count</i></dt> 
<dd>The number of elements in the array, including this header. The minimum value is 2.</dd> 
<dt><i>bmv_entries</i></dt> 
<dd>The number of entries actually filled in by the call. This does not need to be filled out before the call. This value may be zero if no extents were found in the requested range, or if iterated calls have reached the end of the requested range.</dd> 
<dt><i>bmv_iflags</i></dt> 
<dd>For the <b>XFS_IOC_GETBMAPX</b> function, this is a bitmask containing a combination of the following flags:</dd>
</dl> <dl> 
<dt><b>BMV_IF_ATTRFORK</b></dt> 
<dd>Return information about the extended attribute fork.</dd> 
<dt><b>BMV_IF_PREALLOC</b></dt> 
<dd>Return information about unwritten pre-allocated segments.</dd> 
<dt><b>BMV_IF_DELALLOC</b></dt> 
<dd>Return information about delayed allocation reservation segments.</dd> 
<dt><b>BMV_IF_NO_HOLES</b></dt> 
<dd>Do not return information about holes.</dd>
</dl> <p>The other <i>bmv_*</i> fields in the header are ignored.</p>
<p>On successful return from a call, the offset and length values in the header are updated so that the command can be reused to obtain more information. The remaining elements of the array will be filled out by the call as follows:</p>
<dl> 
<dt><i>bmv_offset</i></dt> 
<dd>File offset of segment.</dd> 
<dt><i>bmv_block</i></dt> 
<dd>Physical starting block of segment. If this is -1, then the segment is a hole.</dd> 
<dt><i>bmv_length</i></dt> 
<dd>Length of segment.</dd> 
<dt><i>bmv_oflags</i></dt> 
<dd>The <b>XFS_IOC_GETBMAPX</b> function will fill this field with a combination of the following flags:</dd>
</dl> <dl> 
<dt><b>BMV_OF_PREALLOC</b></dt> 
<dd>The segment is an unwritten pre-allocation.</dd> 
<dt><b>BMV_OF_DELALLOC</b></dt> 
<dd>The segment is a delayed allocation reservation.</dd> 
<dt><b>BMV_OF_LAST</b></dt> 
<dd>This segment is the last in the file.</dd> 
<dt><b>BMV_OF_SHARED</b></dt> 
<dd>This segment shares blocks with other files.</dd>
</dl> <p>The other <i>bmv_*</i> fields are unused in the array of output records.</p>
<p>The <b>XFS_IOC_GETBMAPA</b> command is identical to <b>XFS_IOC_GETBMAP</b> except that information about the attribute fork of the file is returned.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The kernel was not able to copy into the userspace buffer.</dd> 
<dt><b>EFSBADCRC</b></dt> 
<dd>Metadata checksum validation failed while performing the query.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Metadata corruption was encountered while performing the query.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One of the arguments was not valid.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error was encountered while performing the query.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory to perform the query.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
