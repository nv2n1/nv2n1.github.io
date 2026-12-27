---
title: "archive_entry_perms(3)"
name: "archive_entry_perms"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_entry_perms/"
description: "archive_entry_gid, archive_entry_set_gid, archive_entry_uid, archive_entry_set_uid, archive_entry_perm, archive_entry_set_perm, archive_entry_strmode, archive_entry_uname, archive_entry_uname_w, archive_entry_set_uname, archive_entry_copy_uname, archive_entry_copy_uname_w, archive_entry_update_uname_utf8, archive_entry_gname, archive_entry_gname_w, archive_entry_set_gname, archive_entry_copy_gname, archive_entry_copy_gname_w, archive_entry_update_gname_utf8, archive_entry_fflags, archive_entry_fflags_text, archive_entry_set_fflags, archive_entry_copy_fflags_text, archive_entry_copy_fflags_text_w – functions for manipulating ownership and permissions in archive entry descriptions"
---

<p><code>archive_entry_gid</code>, <code>archive_entry_set_gid</code>, <code>archive_entry_uid</code>, <code>archive_entry_set_uid</code>, <code>archive_entry_perm</code>, <code>archive_entry_set_perm</code>, <code>archive_entry_strmode</code>, <code>archive_entry_uname</code>, <code>archive_entry_uname_w</code>, <code>archive_entry_set_uname</code>, <code>archive_entry_copy_uname</code>, <code>archive_entry_copy_uname_w</code>, <code>archive_entry_update_uname_utf8</code>, <code>archive_entry_gname</code>, <code>archive_entry_gname_w</code>, <code>archive_entry_set_gname</code>, <code>archive_entry_copy_gname</code>, <code>archive_entry_copy_gname_w</code>, <code>archive_entry_update_gname_utf8</code>, <code>archive_entry_fflags</code>, <code>archive_entry_fflags_text</code>, <code>archive_entry_set_fflags</code>, <code>archive_entry_copy_fflags_text</code>, <code>archive_entry_copy_fflags_text_w</code> – functions for manipulating ownership and permissions in archive entry descriptions</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive_entry.h&gt;
gid_t
archive_entry_gid(struct archive_entry *a);
void
archive_entry_set_gid(struct archive_entry *a, gid_t gid);
uid_t
archive_entry_uid(struct archive_entry *a);
void
archive_entry_set_uid(struct archive_entry *a, uid_t uid);
mode_t
archive_entry_perm(struct archive_entry *a);
void
archive_entry_set_perm(struct archive_entry *a, mode_t mode);
const char *
archive_entry_strmode(struct archive_entry *a);
const char *
archive_entry_gname(struct archive_entry *a);
const wchar_t *
archive_entry_gname_w(struct archive_entry *a);
void
archive_entry_set_gname(struct archive_entry *a, const char *a);
void
archive_entry_copy_gname(struct archive_entry *a, const char *name);
void
archive_entry_copy_gname_w(struct archive_entry *a, const wchar_t *name);
int
archive_entry_update_gname_utf8(struct archive_entry *a, const char *name);
const char *
archive_entry_uname(struct archive_entry *a);
const wchar_t *
archive_entry_uname_w(struct archive_entry *a);
void
archive_entry_set_uname(struct archive_entry *a, const char *name);
void
archive_entry_copy_uname(struct archive_entry *a, const char *name);
void
archive_entry_copy_uname_w(struct archive_entry *a, const wchar_t *name);
int
archive_entry_update_uname_utf8(struct archive_entry *a, const char *name);
void
archive_entry_fflags(struct archive_entry *a, unsigned long *set_bits, unsigned long *clear_bits);
const char *
archive_entry_fflags_text(struct archive_entry *a);
void
archive_entry_set_fflags(struct archive_entry *a, unsigned long set_bits, unsigned long clear_bits);
const char *
archive_entry_copy_fflags_text(struct archive_entry *a, const char *text);
const wchar_t *
archive_entry_copy_fflags_text_w(struct archive_entry *a, const wchar_t *text);</code></pre><h2>DESCRIPTION</h2> <h3>User id, group id and mode</h3>
<p>The functions <code>archive_entry_uid</code>(), <code>archive_entry_gid</code>(), and <code>archive_entry_perm</code>() can be used to extract the user id, group id and permission from the given entry. The corresponding functions <code>archive_entry_set_uid</code>(), <code>archive_entry_set_gid</code>(), and <code>archive_entry_set_perm</code>() store the given user id, group id and permission in the entry. The permission is also set as a side effect of calling <code>archive_entry_set_mode</code>().</p>
<p><code>archive_entry_strmode</code>() returns a string representation of the permission as used by the long mode of <a href="/docs/linux/man/1-ls/">ls</a>(1).</p> <h3>User and group name</h3>
<p>User and group names can be provided in one of three different ways:</p>
<dl> 
<dt>char *</dt> 
<dd>Multibyte strings in the current locale.</dd> 
<dt>wchar_t *</dt> 
<dd>Wide character strings in the current locale. The accessor functions are named <code>XXX_w</code>().</dd> 
<dt>UTF-8</dt> 
<dd>Unicode strings encoded as UTF-8. These are convenience functions to update both the multibyte and wide character strings at the same time.</dd>
</dl>
<p><code>archive_entry_set_XXX</code>() is an alias for <code>archive_entry_copy_XXX</code>(). The strings are copied, and don't need to outlive the call.</p> <h3>File Flags</h3>
<p>File flags are transparently converted between a bitmap representation and a textual format. For example, if you set the bitmap and ask for text, the library will build a canonical text format. However, if you set a text format and request a text format, you will get back the same text, even if it is ill-formed. If you need to canonicalize a textual flags string, you should first set the text form, then request the bitmap form, then use that to set the bitmap form. Setting the bitmap format will clear the internal text representation and force it to be reconstructed when you next request the text form.</p>
<p>The bitmap format consists of two integers, one containing bits that should be set, the other specifying bits that should be cleared. Bits not mentioned in either bitmap will be ignored. Usually, the bitmap of bits to be cleared will be set to zero. In unusual circumstances, you can force a fully-specified set of file flags by setting the bitmap of flags to clear to the complement of the bitmap of flags to set. (This differs from fflagstostr(3), which only includes names for set bits.) Converting a bitmap to a textual string is a platform-specific operation; bits that are not meaningful on the current platform will be ignored.</p>
<p>The canonical text format is a comma-separated list of flag names. The <code>archive_entry_copy_fflags_text</code>() and <code>archive_entry_copy_fflags_text_w</code>() functions parse the provided text and set the internal bitmap values. This is a platform-specific operation; names that are not meaningful on the current platform will be ignored. The function returns a pointer to the start of the first name that was not recognized, or NULL if every name was recognized. Note that every name — including names that follow an unrecognized name — will be evaluated, and the bitmaps will be set to reflect every name that is recognized. (In particular, this differs from strtofflags(3), which stops parsing at the first unrecognized name.)</p> <h2>SEE ALSO</h2>
<p>archive_entry(3), archive_entry_acl(3), archive_read_disk(3), archive_write_disk(3), libarchive(3)</p> <h2>BUGS</h2>
<p>The platform types <var>uid_t</var> and <var>gid_t</var> are often 16 or 32 bit wide. In this case it is possible that the ids can not be correctly restored from archives and get truncated.</p>
