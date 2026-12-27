---
title: "archive_write_disk(3)"
name: "archive_write_disk"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_disk/"
description: "archive_write_disk_new, archive_write_disk_set_options, archive_write_disk_set_skip_file, archive_write_disk_set_group_lookup, archive_write_disk_set_standard_lookup, archive_write_disk_set_user_lookup – functions for creating objects on disk"
---

<p><code>archive_write_disk_new</code>, <code>archive_write_disk_set_options</code>, <code>archive_write_disk_set_skip_file</code>, <code>archive_write_disk_set_group_lookup</code>, <code>archive_write_disk_set_standard_lookup</code>, <code>archive_write_disk_set_user_lookup</code> – functions for creating objects on disk</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
struct archive *
archive_write_disk_new(void);
int
archive_write_disk_set_options(struct archive *, int flags);
int
archive_write_disk_set_skip_file(struct archive *, dev_t, ino_t);
int
archive_write_disk_set_group_lookup(struct archive *, void *, gid_t (*)(void *, const char *gname, gid_t gid), void (*cleanup)(void *));
int
archive_write_disk_set_standard_lookup(struct archive *);
int
archive_write_disk_set_user_lookup(struct archive *, void *, uid_t (*)(void *, const char *uname, uid_t uid), void (*cleanup)(void *));</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide a complete API for creating objects on disk from struct archive_entry descriptions. They are most naturally used when extracting objects from an archive using the <code>archive_read</code>() interface. The general process is to read struct archive_entry objects from an archive, then write those objects to a struct archive object created using the <code>archive_write_disk</code>() family functions. This interface is deliberately very similar to the <code>archive_write</code>() interface used to write objects to a streaming archive.</p>
<dl> 
<dt><code>archive_write_disk_new</code>()</dt> 
<dd>Allocates and initializes a struct archive object suitable for writing objects to disk.</dd> 
<dt><code>archive_write_disk_set_skip_file</code>()</dt> 
<dd>Records the device and inode numbers of a file that should not be overwritten. This is typically used to ensure that an extraction process does not overwrite the archive from which objects are being read. This capability is technically unnecessary but can be a significant performance optimization in practice.</dd> 
<dt><code>archive_write_disk_set_options</code>()</dt> 
<dd>The options field consists of a bitwise OR of one or more of the following values: <dl> 
<dt><code>ARCHIVE_EXTRACT_ACL</code></dt> 
<dd>Attempt to restore Access Control Lists. By default, extended ACLs are ignored.</dd> 
<dt><code>ARCHIVE_EXTRACT_CLEAR_NOCHANGE_FFLAGS</code></dt> 
<dd>Before removing a file system object prior to replacing it, clear platform-specific file flags which might prevent its removal.</dd> 
<dt><code>ARCHIVE_EXTRACT_FFLAGS</code></dt> 
<dd>Attempt to restore file attributes (file flags). By default, file attributes are ignored. See <a href="/docs/linux/man/1-chattr/">chattr</a>(1) (Linux) or chflags(1) (FreeBSD, Mac OS X) for more information on file attributes.</dd> 
<dt><code>ARCHIVE_EXTRACT_MAC_METADATA</code></dt> 
<dd>Mac OS X specific. Restore metadata using copyfile(3). By default, copyfile(3) metadata is ignored.</dd> 
<dt><code>ARCHIVE_EXTRACT_NO_OVERWRITE</code></dt> 
<dd>Existing files on disk will not be overwritten. By default, existing regular files are truncated and overwritten; existing directories will have their permissions updated; other pre-existing objects are unlinked and recreated from scratch.</dd> 
<dt><code>ARCHIVE_EXTRACT_OWNER</code></dt> 
<dd>The user and group IDs should be set on the restored file. By default, the user and group IDs are not restored.</dd> 
<dt><code>ARCHIVE_EXTRACT_PERM</code></dt> 
<dd>Full permissions (including SGID, SUID, and sticky bits) should be restored exactly as specified, without obeying the current umask. Note that SUID and SGID bits can only be restored if the user and group ID of the object on disk are correct. If <code>ARCHIVE_EXTRACT_OWNER</code> is not specified, then SUID and SGID bits will only be restored if the default user and group IDs of newly-created objects on disk happen to match those specified in the archive entry. By default, only basic permissions are restored, and umask is obeyed.</dd> 
<dt><code>ARCHIVE_EXTRACT_SAFE_WRITES</code></dt> 
<dd>Extract files atomically, by first creating a unique temporary file and then renaming it to its required destination name. This avoids a race where an application might see a partial file (or no file) during extraction.</dd> 
<dt><code>ARCHIVE_EXTRACT_SECURE_NOABSOLUTEPATHS</code></dt> 
<dd>Refuse to extract an absolute path. The default is to not refuse such paths.</dd> 
<dt><code>ARCHIVE_EXTRACT_SECURE_NODOTDOT</code></dt> 
<dd>Refuse to extract a path that contains a .. element anywhere within it. The default is to not refuse such paths. Note that paths ending in .. always cause an error, regardless of this flag.</dd> 
<dt><code>ARCHIVE_EXTRACT_SECURE_SYMLINKS</code></dt> 
<dd>Refuse to extract any object whose final location would be altered by a symlink on disk. This is intended to help guard against a variety of mischief caused by archives that (deliberately or otherwise) extract files outside of the current directory. The default is not to perform this check. If <code>ARCHIVE_EXTRACT_UNLINK</code> is specified together with this option, the library will remove any intermediate symlinks it finds and return an error only if such symlink could not be removed.</dd> 
<dt><code>ARCHIVE_EXTRACT_SPARSE</code></dt> 
<dd>Scan data for blocks of NUL bytes and try to recreate them with holes. This results in sparse files, independent of whether the archive format supports or uses them.</dd> 
<dt><code>ARCHIVE_EXTRACT_TIME</code></dt> 
<dd>The timestamps (mtime, ctime, and atime) should be restored. By default, they are ignored. Note that restoring of atime is not currently supported.</dd> 
<dt><code>ARCHIVE_EXTRACT_UNLINK</code></dt> 
<dd>Existing files on disk will be unlinked before any attempt to create them. In some cases, this can prove to be a significant performance improvement. By default, existing files are truncated and rewritten, but the file is not recreated. In particular, the default behavior does not break existing hard links.</dd> 
<dt><code>ARCHIVE_EXTRACT_XATTR</code></dt> 
<dd>Attempt to restore extended file attributes. By default, they are ignored. See <a href="/docs/linux/man/7-xattr/">xattr</a>(7) (Linux), xattr(2) (Mac OS X), or getextattr(8) (FreeBSD) for more information on extended file attributes.</dd> </dl> </dd> 
<dt><code>archive_write_disk_set_group_lookup</code>(), <code>archive_write_disk_set_user_lookup</code>()</dt> 
<dd>The struct archive_entry objects contain both names and ids that can be used to identify users and groups. These names and ids describe the ownership of the file itself and also appear in ACL lists. By default, the library uses the ids and ignores the names, but this can be overridden by registering user and group lookup functions. To register, you must provide a lookup function which accepts both a name and id and returns a suitable id. You may also provide a void * pointer to a private data structure and a cleanup function for that data. The cleanup function will be invoked when the struct archive object is destroyed.</dd> 
<dt><code>archive_write_disk_set_standard_lookup</code>()</dt> 
<dd>This convenience function installs a standard set of user and group lookup functions. These functions use <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3) and <a href="/docs/linux/man/3-getgrnam/">getgrnam</a>(3) to convert names to ids, defaulting to the ids if the names cannot be looked up. These functions also implement a simple memory cache to reduce the number of calls to <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3) and <a href="/docs/linux/man/3-getgrnam/">getgrnam</a>(3).</dd>
</dl><p>More information about the <var>struct archive</var> object and the overall design of the library can be found in the libarchive(3) overview. Many of these functions are also documented under archive_write(3).</p><h2>RETURN VALUES</h2>
<p>Most functions return <code>ARCHIVE_OK</code> (zero) on success, or one of several non-zero error codes for errors. Specific error codes include: <code>ARCHIVE_RETRY</code> for operations that might succeed if retried, <code>ARCHIVE_WARN</code> for unusual conditions that do not prevent further operations, and <code>ARCHIVE_FATAL</code> for serious errors that make remaining operations impossible.</p>
<p><code>archive_write_disk_new</code>() returns a pointer to a newly-allocated struct archive object.</p>
<p><code>archive_write_data</code>() returns a count of the number of bytes actually written, or <code>-1</code> on error.</p> <h2>ERRORS</h2>
<p>Detailed error codes and textual descriptions are available from the <code>archive_errno</code>() and <code>archive_error_string</code>() functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read(3), archive_write(3), libarchive(3)</p> <h2>HISTORY</h2>
<p>The <code>libarchive</code> library first appeared in FreeBSD 5.3. The <code>archive_write_disk</code> interface was added to <code>libarchive 2.0</code> and first appeared in FreeBSD 6.3.</p> <h2>AUTHORS</h2>
<p>The <code>libarchive</code> library was written by Tim Kientzle ⟨kientzle@acm.org⟩.</p> <h2>BUGS</h2>
<p>Directories are actually extracted in two distinct phases. Directories are created during <code>archive_write_header</code>(), but final permissions are not set until <code>archive_write_close</code>(). This separation is necessary to correctly handle borderline cases such as a non-writable directory containing files, but can cause unexpected results. In particular, directory permissions are not fully restored until the archive is closed. If you use <a href="/docs/linux/man/2-chdir/">chdir</a>(2) to change the current directory between calls to <code>archive_read_extract</code>() or before calling <code>archive_read_close</code>(), you may confuse the permission-setting logic with the result that directory permissions are restored incorrectly.</p>
<p>The library attempts to create objects with filenames longer than <code>PATH_MAX</code> by creating prefixes of the full path and changing the current directory. Currently, this logic is limited in scope; the fixup pass does not work correctly for such objects and the symlink security check option disables the support for very long pathnames.</p>
<p>Restoring the path aa/../bb does create each intermediate directory. In particular, the directory aa is created as well as the final object bb. In theory, this can be exploited to create an entire directory hierarchy with a single request. Of course, this does not work if the <code>ARCHIVE_EXTRACT_NODOTDOT</code> option is specified.</p>
<p>Implicit directories are always created obeying the current umask. Explicit objects are created obeying the current umask unless <code>ARCHIVE_EXTRACT_PERM</code> is specified, in which case they current umask is ignored.</p>
<p>SGID and SUID bits are restored only if the correct user and group could be set. If <code>ARCHIVE_EXTRACT_OWNER</code> is not specified, then no attempt is made to set the ownership. In this case, SGID and SUID bits are restored only if the user and group of the final object happen to match those specified in the entry.</p>
<p>The “standard” user-id and group-id lookup functions are not the defaults because <a href="/docs/linux/man/3-getgrnam/">getgrnam</a>(3) and <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3) are sometimes too large for particular applications. The current design allows the application author to use a more compact implementation when appropriate.</p>
<p>There should be a corresponding <code>archive_read_disk</code> interface that walks a directory hierarchy and returns archive entry objects.</p>
