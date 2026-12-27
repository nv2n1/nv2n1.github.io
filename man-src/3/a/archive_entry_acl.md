---
title: "archive_entry_acl(3)"
name: "archive_entry_acl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_entry_acl/"
description: "archive_entry_acl_add_entry, archive_entry_acl_add_entry_w, archive_entry_acl_clear, archive_entry_acl_count, archive_entry_acl_from_text, archive_entry_acl_from_text_w, archive_entry_acl_next, archive_entry_acl_reset, archive_entry_acl_to_text, archive_entry_acl_to_text_w, archive_entry_acl_types – functions for manipulating Access Control Lists in archive entry descriptions"
---

<p><code>archive_entry_acl_add_entry</code>, <code>archive_entry_acl_add_entry_w</code>, <code>archive_entry_acl_clear</code>, <code>archive_entry_acl_count</code>, <code>archive_entry_acl_from_text</code>, <code>archive_entry_acl_from_text_w</code>, <code>archive_entry_acl_next</code>, <code>archive_entry_acl_reset</code>, <code>archive_entry_acl_to_text</code>, <code>archive_entry_acl_to_text_w</code>, <code>archive_entry_acl_types</code> – functions for manipulating Access Control Lists in archive entry descriptions</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive_entry.h&gt;
void
archive_entry_acl_add_entry(struct archive_entry *a, int type, int permset, int tag, int qualifier, const char *name);
void
archive_entry_acl_add_entry_w(struct archive_entry *a, int type, int permset, int tag, int qualifier, const wchar_t *name);
void
archive_entry_acl_clear(struct archive_entry *a);
int
archive_entry_acl_count(struct archive_entry *a, int type);
int
archive_entry_acl_from_text(struct archive_entry *a, const char *text, int type);
int
archive_entry_acl_from_text_w(struct archive_entry *a, const wchar_t *text, int type);
int
archive_entry_acl_next(struct archive_entry *a, int type, int *ret_type, int *ret_permset, int *ret_tag, int *ret_qual, const char **ret_name);
int
archive_entry_acl_reset(struct archive_entry *a, int type);
char *
archive_entry_acl_to_text(struct archive_entry *a, ssize_t *len_p, int flags);
wchar_t *
archive_entry_acl_to_text_w(struct archive_entry *a, ssize_t *len_p, int flags);
int
archive_entry_acl_types(struct archive_entry *a);</code></pre><h2>DESCRIPTION</h2>
<p>The “Access Control Lists (ACLs)” extend the standard Unix permission model. The ACL interface of <code>libarchive</code> supports both POSIX.1e and NFSv4 style ACLs. Use of ACLs is restricted by various levels of ACL support in operating systems, file systems and archive formats.</p> <h3>POSIX.1e Access Control Lists</h3>
<p>A POSIX.1e ACL consists of a number of independent entries. Each entry specifies the permission set as a bitmask of basic permissions. Valid permissions in the <var>permset</var> are:</p> <dl> 
<dt><code>ARCHIVE_ENTRY_ACL_READ</code> (<b>r</b>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>ARCHIVE_ENTRY_ACL_WRITE</code> (<b>w</b>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>ARCHIVE_ENTRY_ACL_EXECUTE</code> (<b>x</b>)</dt> <dd style="width: auto;"> </dd>
</dl><p>The permissions correspond to the normal Unix permissions.</p><p>The <var>tag</var> specifies the principal to which the permission applies. Valid values are:</p>
<dl> 
<dt><code>ARCHIVE_ENTRY_ACL_USER</code></dt> 
<dd>The user specified by the name field.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_USER_OBJ</code></dt> 
<dd>The owner of the file.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_GROUP</code></dt> 
<dd>The group specified by the name field.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_GROUP_OBJ</code></dt> 
<dd>The group which owns the file.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_MASK</code></dt> 
<dd>The maximum permissions to be obtained via group permissions.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_OTHER</code></dt> 
<dd>Any principal who is not the file owner or a member of the owning group.</dd>
</dl>
<p>The principals <code>ARCHIVE_ENTRY_ACL_USER_OBJ</code>, <code>ARCHIVE_ENTRY_ACL_GROUP_OBJ</code> and <code>ARCHIVE_ENTRY_ACL_OTHER</code> are equivalent to user, group and other in the classic Unix permission model and specify non-extended ACL entries.</p>
<p>All files have an access ACL (<code>ARCHIVE_ENTRY_ACL_TYPE_ACCESS</code>). This specifies the permissions required for access to the file itself. Directories have an additional ACL (<code>ARCHIVE_ENTRY_ACL_TYPE_DEFAULT</code>), which controls the initial access ACL for newly-created directory entries.</p> <h3>NFSv4 Access Control Lists</h3>
<p>A NFSv4 ACL consists of multiple individual entries called Access Control Entries (ACEs).</p>
<p>There are four possible types of a NFSv4 ACE:</p>
<dl> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_ALLOW</code></dt> 
<dd>Allow principal to perform actions requiring given permissions.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_DENY</code></dt> 
<dd>Prevent principal from performing actions requiring given permissions.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_AUDIT</code></dt> 
<dd>Log access attempts by principal which require given permissions.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_ALARM</code></dt> 
<dd>Trigger a system alarm on access attempts by principal which require given permissions.</dd>
</dl>
<p>The <var>tag</var> specifies the principal to which the permission applies. Valid values are:</p>
<dl> 
<dt><code>ARCHIVE_ENTRY_ACL_USER</code></dt> 
<dd>The user specified by the name field.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_USER_OBJ</code></dt> 
<dd>The owner of the file.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_GROUP</code></dt> 
<dd>The group specified by the name field.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_GROUP_OBJ</code></dt> 
<dd>The group which owns the file.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_EVERYONE</code></dt> 
<dd>Any principal who is not the file owner or a member of the owning group.</dd>
</dl>
<p>Entries with the <code>ARCHIVE_ENTRY_ACL_USER</code> or <code>ARCHIVE_ENTRY_ACL_GROUP</code> tag store the user and group name in the <var>name</var> string and optionally the user or group ID in the <var>qualifier</var> integer.</p>
<p>NFSv4 ACE permissions and flags are stored in the same <var>permset</var> bitfield. Some permissions share the same constant and permission character but have different effect on directories than on files. The following ACE permissions are supported:</p> <dl> 
<dt><code>ARCHIVE_ENTRY_ACL_READ_DATA</code> (<b>r</b>)</dt> 
<dd>Read data (file).</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_LIST_DIRECTORY</code> (<b>r</b>)</dt> 
<dd>List entries (directory).</dd> 
<dt>ARCHIVE_ENTRY_ACL_WRITE_DATA (<b>w</b>)</dt> 
<dd>Write data (file).</dd> 
<dt>ARCHIVE_ENTRY_ACL_ADD_FILE (<b>w</b>)</dt> 
<dd>Create files (directory).</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_EXECUTE</code> (<b>x</b>)</dt> 
<dd>Execute file or change into a directory.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_APPEND_DATA</code> (<b>p</b>)</dt> 
<dd>Append data (file).</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_ADD_SUBDIRECTORY</code> (<b>p</b>)</dt> 
<dd>Create subdirectories (directory).</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_DELETE_CHILD</code> (<b>D</b>)</dt> 
<dd>Remove files and subdirectories inside a directory.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_DELETE</code> (<b>d</b>)</dt> 
<dd>Remove file or directory.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_READ_ATTRIBUTES</code> (<b>a</b>)</dt> 
<dd>Read file or directory attributes.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_WRITE_ATTRIBUTES</code> (<b>A</b>)</dt> 
<dd>Write file or directory attributes.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_READ_NAMED_ATTRS</code> (<b>R</b>)</dt> 
<dd>Read named file or directory attributes.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_WRITE_NAMED_ATTRS</code> (<b>W</b>)</dt> 
<dd>Write named file or directory attributes.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_READ_ACL</code> (<b>c</b>)</dt> 
<dd>Read file or directory ACL.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_WRITE_ACL</code> (<b>C</b>)</dt> 
<dd>Write file or directory ACL.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_WRITE_OWNER</code> (<b>o</b>)</dt> 
<dd>Change owner of a file or directory.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_SYNCHRONIZE</code> (<b>s</b>)</dt> 
<dd>Use synchronous I/O.</dd>
</dl> <p>The following NFSv4 ACL inheritance flags are supported:</p> <dl> 
<dt><code>ARCHIVE_ENTRY_ACL_ENTRY_FILE_INHERIT</code> (<b>f</b>)</dt> 
<dd>Inherit parent directory ACE to files.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_ENTRY_DIRECTORY_INHERIT</code> (<b>d</b>)</dt> 
<dd>Inherit parent directory ACE to subdirectories.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_ENTRY_INHERIT_ONLY</code> (<b>i</b>)</dt> 
<dd>Only inherit, do not apply the permission on the directory itself.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_ENTRY_NO_PROPAGATE_INHERIT</code> (<b>n</b>)</dt> 
<dd>Do not propagate inherit flags. Only first-level entries inherit ACLs.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_ENTRY_SUCCESSFUL_ACCESS</code> (<b>S</b>)</dt> 
<dd>Trigger alarm or audit on successful access.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_ENTRY_FAILED_ACCESS</code> (<b>F</b>)</dt> 
<dd>Trigger alarm or audit on failed access.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_ENTRY_INHERITED</code> (<b>I</b>)</dt> 
<dd>Mark that ACE was inherited.</dd>
</dl> <h3>Functions</h3>
<p><code>archive_entry_acl_add_entry</code>() and <code>archive_entry_acl_add_entry_w</code>() add a single ACL entry. For the access ACL and non-extended principals, the classic Unix permissions are updated. An archive entry cannot contain both POSIX.1e and NFSv4 ACL entries.</p>
<p><code>archive_entry_acl_clear</code>() removes all ACL entries and resets the enumeration pointer.</p>
<p><code>archive_entry_acl_count</code>() counts the ACL entries that have the given type mask. <var>type</var> can be the bitwise-or of</p> <dl> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_ACCESS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_DEFAULT</code></dt> <dd style="width: auto;"> </dd>
</dl><p>for POSIX.1e ACLs and</p><dl> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_ALLOW</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_DENY</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_AUDIT</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_ALARM</code></dt> <dd style="width: auto;"> </dd>
</dl><p>for NFSv4 ACLs. For POSIX.1e ACLs if <code>ARCHIVE_ENTRY_ACL_TYPE_ACCESS</code> is included and at least one extended ACL entry is found, the three non-extended ACLs are added.</p><p><code>archive_entry_acl_from_text</code>() and <code>archive_entry_acl_from_text_w</code>() add new (or merge with existing) ACL entries from (wide) text. The argument <var>type</var> may take one of the following values:</p> <dl> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_ACCESS</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_DEFAULT</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_NFS4</code></dt> <dd style="width: auto;"> </dd>
</dl><p>Supports all formats that can be created with <code>archive_entry_acl_to_text</code>() or respectively <code>archive_entry_acl_to_text_w</code>(). Existing ACL entries are preserved. To get a clean new ACL from text <code>archive_entry_acl_clear</code>() must be called first. Entries prefixed with “default:” are treated as <code>ARCHIVE_ENTRY_ACL_TYPE_DEFAULT</code> unless <var>type</var> is <code>ARCHIVE_ENTRY_ACL_TYPE_NFS4</code>. Invalid entries, non-parseable ACL entries and entries beginning with the ‘#’ character (comments) are skipped.</p><p><code>archive_entry_acl_next</code>() return the next entry of the ACL list. This functions may only be called after <code>archive_entry_acl_reset</code>() has indicated the presence of extended ACL entries.</p>
<p><code>archive_entry_acl_reset</code>() prepare reading the list of ACL entries with <code>archive_entry_acl_next</code>(). The function returns 0 if no non-extended ACLs are found. In this case, the access permissions should be obtained by archive_entry_mode(3) or set using <a href="/docs/linux/man/2-chmod/">chmod</a>(2). Otherwise, the function returns the same value as <code>archive_entry_acl_count</code>().</p>
<p><code>archive_entry_acl_to_text</code>() and <code>archive_entry_acl_to_text_w</code>() convert the ACL entries for the given type into a (wide) string of ACL entries separated by newline. If the pointer <var>len_p</var> is not NULL, then the function shall return the length of the string (not including the NULL terminator) in the location pointed to by <var>len_p</var>. The <var>flag</var> argument is a bitwise-or.</p>
<p>The following flags are effective only on POSIX.1e ACL:</p> <dl> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_ACCESS</code></dt> 
<dd>Output access ACLs.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_TYPE_DEFAULT</code></dt> 
<dd>Output POSIX.1e default ACLs.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_STYLE_MARK_DEFAULT</code></dt> 
<dd>Prefix each default ACL entry with the word “default:”.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_STYLE_SOLARIS</code></dt> 
<dd>The mask and other ACLs don not contain a double colon.</dd>
</dl> <p>The following flags are effective only on NFSv4 ACL:</p> <dl> 
<dt><code>ARCHIVE_ENTRY_ACL_STYLE_COMPACT</code></dt> 
<dd>Do not output minus characters for unset permissions and flags in NFSv4 ACL permission and flag fields.</dd>
</dl> <p>The following flags are effective on both POSIX.1e and NFSv4 ACL:</p> <dl> 
<dt><code>ARCHIVE_ENTRY_ACL_STYLE_EXTRA_ID</code></dt> 
<dd>Add an additional colon-separated field containing the user or group id.</dd> 
<dt><code>ARCHIVE_ENTRY_ACL_STYLE_SEPARATOR_COMMA</code></dt> 
<dd>Separate ACL entries with comma instead of newline.</dd>
</dl> <p>If the archive entry contains NFSv4 ACLs, all types of NFSv4 ACLs are returned. It the entry contains POSIX.1e ACLs and none of the flags <code>ARCHIVE_ENTRY_ACL_TYPE_ACCESS</code> or <code>ARCHIVE_ENTRY_ACL_TYPE_DEFAULT</code> are specified, both access and default entries are returned and default entries are prefixed with “default:”.</p>
<p><code>archive_entry_acl_types</code>() get ACL entry types contained in an archive entry's ACL. As POSIX.1e and NFSv4 ACL entries cannot be mixed, this function is a very efficient way to detect if an ACL already contains POSIX.1e or NFSv4 ACL entries.</p> <h2>RETURN VALUES</h2>
<p><code>archive_entry_acl_count</code>() and <code>archive_entry_acl_reset</code>() returns the number of ACL entries that match the given type mask. For POSIX.1e ACLS if the type mask includes <code>ARCHIVE_ENTRY_ACL_TYPE_ACCESS</code> and at least one extended ACL entry exists, the three classic Unix permissions are counted.</p>
<p><code>archive_entry_acl_from_text</code>() and <code>archive_entry_acl_from_text_w</code>() return <code>ARCHIVE_OK</code> if all entries were successfully parsed and <code>ARCHIVE_WARN</code> if one or more entries were invalid or non-parseable.</p>
<p><code>archive_entry_acl_next</code>() returns <code>ARCHIVE_OK</code> on success, <code>ARCHIVE_EOF</code> if no more ACL entries exist and <code>ARCHIVE_WARN</code> if <code>archive_entry_acl_reset</code>() has not been called first.</p>
<p><code>archive_entry_acl_to_text</code>() returns a string representing the ACL entries matching the given type and flags on success or NULL on error.</p>
<p><code>archive_entry_acl_to_text_w</code>() returns a wide string representing the ACL entries matching the given type and flags on success or NULL on error.</p>
<p><code>archive_entry_acl_types</code>() returns a bitmask of ACL entry types or 0 if archive entry has no ACL entries.</p> <h2>SEE ALSO</h2>
<p>archive_entry(3), libarchive(3)</p>
