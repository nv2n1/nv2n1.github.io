---
title: "archive_entry_stat(3)"
name: "archive_entry_stat"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_entry_stat/"
description: "archive_entry_stat, archive_entry_copy_stat, archive_entry_filetype, archive_entry_set_filetype, archive_entry_mode, archive_entry_set_mode, archive_entry_size, archive_entry_size_is_set, archive_entry_set_size, archive_entry_unset_size, archive_entry_dev, archive_entry_set_dev, archive_entry_dev_is_set, archive_entry_devmajor, archive_entry_set_devmajor, archive_entry_devminor, archive_entry_set_devminor, archive_entry_ino, archive_entry_set_ino, archive_entry_ino_is_set, archive_entry_ino64, archive_entry_set_ino64, archive_entry_nlink, archive_entry_rdev, archive_entry_set_rdev, archive_entry_rdevmajor, archive_entry_set_rdevmajor, archive_entry_rdevminor, archive_entry_set_rdevminor – accessor functions for manipulating archive entry descriptions"
---

<p><code>archive_entry_stat</code>, <code>archive_entry_copy_stat</code>, <code>archive_entry_filetype</code>, <code>archive_entry_set_filetype</code>, <code>archive_entry_mode</code>, <code>archive_entry_set_mode</code>, <code>archive_entry_size</code>, <code>archive_entry_size_is_set</code>, <code>archive_entry_set_size</code>, <code>archive_entry_unset_size</code>, <code>archive_entry_dev</code>, <code>archive_entry_set_dev</code>, <code>archive_entry_dev_is_set</code>, <code>archive_entry_devmajor</code>, <code>archive_entry_set_devmajor</code>, <code>archive_entry_devminor</code>, <code>archive_entry_set_devminor</code>, <code>archive_entry_ino</code>, <code>archive_entry_set_ino</code>, <code>archive_entry_ino_is_set</code>, <code>archive_entry_ino64</code>, <code>archive_entry_set_ino64</code>, <code>archive_entry_nlink</code>, <code>archive_entry_rdev</code>, <code>archive_entry_set_rdev</code>, <code>archive_entry_rdevmajor</code>, <code>archive_entry_set_rdevmajor</code>, <code>archive_entry_rdevminor</code>, <code>archive_entry_set_rdevminor</code> – accessor functions for manipulating archive entry descriptions</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive_entry.h&gt;
const struct stat *
archive_entry_stat(struct archive_entry *a);
void
archive_entry_copy_stat(struct archive_entry *a, const struct stat *sb);
mode_t
archive_entry_filetype(struct archive_entry *a);
void
archive_entry_set_filetype(struct archive_entry *a, unsigned int type);
mode_t
archive_entry_mode(struct archive_entry *a);
void
archive_entry_set_mode(struct archive_entry *a, mode_t mode);
int64_t
archive_entry_size(struct archive_entry *a);
int
archive_entry_size_is_set(struct archive_entry *a);
void
archive_entry_set_size(struct archive_entry *a, int64_t size);
void
archive_entry_unset_size(struct archive_entry *a);
dev_t
archive_entry_dev(struct archive_entry *a);
void
archive_entry_set_dev(struct archive_entry *a, dev_t dev);
int
archive_entry_dev_is_set(struct archive_entry *a);
dev_t
archive_entry_devmajor(struct archive_entry *a);
void
archive_entry_set_devmajor(struct archive_entry *a, dev_t major);
dev_t
archive_entry_devminor(struct archive_entry *a);
void
archive_entry_set_devminor(struct archive_entry *a, dev_t minor);
ino_t
archive_entry_ino(struct archive_entry *a);
void
archive_entry_set_ino(struct archive_entry *a, unsigned long ino);
int
archive_entry_ino_is_set(struct archive_entry *a);
int64_t
archive_entry_ino64(struct archive_entry *a);
void
archive_entry_set_ino64(struct archive_entry *a, int64_t ino);
unsigned int
archive_entry_nlink(struct archive_entry *a);
void
archive_entry_set_nlink(struct archive_entry *a, unsigned int count);
dev_t
archive_entry_rdev(struct archive_entry *a);
dev_t
archive_entry_rdevmajor(struct archive_entry *a);
dev_t
archive_entry_rdevminor(struct archive_entry *a);
void
archive_entry_set_rdev(struct archive_entry *a, dev_t dev);
void
archive_entry_set_rdevmajor(struct archive_entry *a, dev_t major);
void
archive_entry_set_rdevminor(struct archive_entry *a, dev_t minor);</code></pre><h2>DESCRIPTION</h2> <h3>Copying to and from <var>struct stat</var></h3>
<p>The function <code>archive_entry_stat</code>() converts the various fields stored in the archive entry to the format used by <a href="/docs/linux/man/2-stat/">stat</a>(2). The return value remains valid until either <code>archive_entry_clear</code>() or <code>archive_entry_free</code>() is called. It is not affected by calls to the set accessor functions. It currently sets the following values in <var>struct stat</var>: <var>st_atime</var>, <var>st_ctime</var>, <var>st_dev</var>, <var>st_gid</var>, <var>st_ino</var>, <var>st_mode</var>, <var>st_mtime</var>, <var>st_nlink</var>, <var>st_rdev</var>, <var>st_size</var>, <var>st_uid</var>. In addition, <var>st_birthtime</var> and high-precision information for time-related fields will be included on platforms that support it.</p>
<p>The function <code>archive_entry_copy_stat</code>() copies fields from the platform's <var>struct stat</var>. Fields not provided by <var>struct stat</var> are unchanged.</p> <h3>General accessor functions</h3>
<p>The functions <code>archive_entry_filetype</code>() and <code>archive_entry_set_filetype</code>() get respectively set the filetype. The file type is one of the following constants:</p> <dl> 
<dt>AE_IFREG</dt> 
<dd>Regular file</dd> 
<dt>AE_IFLNK</dt> 
<dd>Symbolic link</dd> 
<dt>AE_IFSOCK</dt> 
<dd>Socket</dd> 
<dt>AE_IFCHR</dt> 
<dd>Character device</dd> 
<dt>AE_IFBLK</dt> 
<dd>Block device</dd> 
<dt>AE_IFDIR</dt> 
<dd>Directory</dd> 
<dt>AE_IFIFO</dt> 
<dd>Named pipe (fifo)</dd>
</dl><p>Not all file types are supported by all platforms. The constants used by <a href="/docs/linux/man/2-stat/">stat</a>(2) may have different numeric values from the corresponding constants above.</p><p>The functions <code>archive_entry_mode</code>() and <code>archive_entry_set_mode</code>() get/set a combination of file type and permissions and provide the equivalent of <var>st_mode</var>. Use of <code>archive_entry_filetype</code>() and <code>archive_entry_perm</code>() for getting and <code>archive_entry_set_filetype</code>() and <code>archive_entry_set_perm</code>() for setting is recommended.</p>
<p>The function <code>archive_entry_size</code>() returns the file size, if it has been set, and 0 otherwise. <code>archive_entry_size_is_set</code>() can be used to query that status. <code>archive_entry_set_size</code>() and <code>archive_entry_unset_size</code>() set and unset the size, respectively.</p>
<p>The number of references (hardlinks) can be obtained by calling <code>archive_entry_nlink</code>() and set with <code>archive_entry_set_nlink</code>().</p> <h3>Identifying unique files</h3>
<p>The functions <code>archive_entry_dev</code>() and <code>archive_entry_ino64</code>() are used by archive_entry_linkify(3) to find hardlinks. The pair of device and inode is supposed to identify hardlinked files.</p>
<p>The device major and minor number can be obtained independently using <code>archive_entry_devmajor</code>() and <code>archive_entry_devminor</code>(). The device can be set either via <code>archive_entry_set_dev</code>() or by the combination of major and minor number using <code>archive_entry_set_devmajor</code>() and <code>archive_entry_set_devminor</code>().</p>
<p>The inode number can be obtained using <code>archive_entry_ino</code>(). This is a legacy interface that uses the platform <var>ino_t</var>, which may be very small. To set the inode number, <code>archive_entry_set_ino64</code>() is the preferred interface.</p> <h3>Accessor functions for block and character devices</h3>
<p>Block and character devices are characterised either using a device number or a pair of major and minor number. The combined device number can be obtained with <code>archive_device_rdev</code>() and set with <code>archive_device_set_rdev</code>(). The major and minor numbers are accessed by <code>archive_device_rdevmajor</code>(), <code>archive_device_rdevminor</code>() <code>archive_device_set_rdevmajor</code>() and <code>archive_device_set_rdevminor</code>().</p>
<p>The process of splitting the combined device number into major and minor number and the reverse process of combing them differs between platforms. Some archive formats use the combined form, while other formats use the split form.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-stat/">stat</a>(2), archive_entry_acl(3), archive_entry_perms(3), archive_entry_time(3), libarchive(3)</p>
