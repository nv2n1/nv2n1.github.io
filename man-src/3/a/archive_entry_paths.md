---
title: "archive_entry_paths(3)"
name: "archive_entry_paths"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_entry_paths/"
description: "archive_entry_hardlink, archive_entry_hardlink_w, archive_entry_set_hardlink, archive_entry_copy_hardlink, archive_entry_copy_hardlink_w, archive_entry_update_hardlink_utf8, archive_entry_set_link, archive_entry_copy_link, archive_entry_copy_link_w, archive_entry_update_link_utf8, archive_entry_pathname, archive_entry_pathname_w, archive_entry_set_pathname, archive_entry_copy_pathname, archive_entry_copy_pathname_w, archive_entry_update_pathname_utf8, archive_entry_sourcepath, archive_entry_copy_sourcepath, archive_entry_symlink, archive_entry_symlink_w, archive_entry_set_symlink, archive_entry_copy_symlink, archive_entry_copy_symlink_w, archive_entry_update_symlink_utf8 – functions for manipulating path names in archive entry descriptions"
---

<p><code>archive_entry_hardlink</code>, <code>archive_entry_hardlink_w</code>, <code>archive_entry_set_hardlink</code>, <code>archive_entry_copy_hardlink</code>, <code>archive_entry_copy_hardlink_w</code>, <code>archive_entry_update_hardlink_utf8</code>, <code>archive_entry_set_link</code>, <code>archive_entry_copy_link</code>, <code>archive_entry_copy_link_w</code>, <code>archive_entry_update_link_utf8</code>, <code>archive_entry_pathname</code>, <code>archive_entry_pathname_w</code>, <code>archive_entry_set_pathname</code>, <code>archive_entry_copy_pathname</code>, <code>archive_entry_copy_pathname_w</code>, <code>archive_entry_update_pathname_utf8</code>, <code>archive_entry_sourcepath</code>, <code>archive_entry_copy_sourcepath</code>, <code>archive_entry_symlink</code>, <code>archive_entry_symlink_w</code>, <code>archive_entry_set_symlink</code>, <code>archive_entry_copy_symlink</code>, <code>archive_entry_copy_symlink_w</code>, <code>archive_entry_update_symlink_utf8</code> – functions for manipulating path names in archive entry descriptions</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive_entry.h&gt;
const char *
archive_entry_hardlink(struct archive_entry *a);
const wchar_t *
archive_entry_hardlink_w(struct archive_entry *a);
void
archive_entry_set_hardlink(struct archive_entry *a, const char *path);
void
archive_entry_copy_hardlink(struct archive_entry *a, const char *path);
void
archive_entry_copy_hardlink_w(struct archive_entry *a, const wchar_t *path);
int
archive_entry_update_hardlink_utf8(struct archive_entry *a, const char *path);
void
archive_entry_set_link(struct archive_entry *a, const char *path);
void
archive_entry_copy_link(struct archive_entry *a, const char *path);
void
archive_entry_copy_link_w(struct archive_entry *a, const wchar_t *path);
int
archive_entry_update_link_utf8(struct archive_entry *a, const char *path);
const char *
archive_entry_pathname(struct archive_entry *a);
const wchar_t *
archive_entry_pathname_w(struct archive_entry *a);
void
archive_entry_set_pathname(struct archive_entry *a, const char *path);
void
archive_entry_copy_pathname(struct archive_entry *a, const char *path);
void
archive_entry_copy_pathname_w(struct archive_entry *a, const wchar_t *path);
int
archive_entry_update_pathname_utf8(struct archive_entry *a, const char *path);
const char *
archive_entry_sourcepath(struct archive_entry *a);
void
archive_entry_copy_sourcepath(struct archive_entry *a, const char *path);
const char *
archive_entry_symlink(struct archive_entry *a);
const wchar_t *
archive_entry_symlink_w(struct archive_entry *a);
void
archive_entry_set_symlink(struct archive_entry *a, const char *path);
void
archive_entry_copy_symlink(struct archive_entry *a, const char *path);
void
archive_entry_copy_symlink_w(struct archive_entry *a, const wchar_t *path);
int
archive_entry_update_symlink_utf8(struct archive_entry *a, const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Path names supported by archive_entry(3):</p>
<dl> 
<dt>hardlink</dt> 
<dd>Destination of the hardlink.</dd> 
<dt>link</dt> 
<dd>Update only. For a symlink, update the destination. Otherwise, make the entry a hardlink and alter the destination for that.</dd> 
<dt>pathname</dt> 
<dd>Path in the archive</dd> 
<dt>sourcepath</dt> 
<dd>Path on the disk for use by archive_read_disk(3).</dd> 
<dt>symlink</dt> 
<dd>Destination of the symbolic link.</dd>
</dl>
<p>Path names can be provided in one of three different ways:</p>
<dl> 
<dt>char *</dt> 
<dd>Multibyte strings in the current locale.</dd> 
<dt>wchar_t *</dt> 
<dd>Wide character strings in the current locale. The accessor functions are named <code>XXX_w</code>().</dd> 
<dt>UTF-8</dt> 
<dd>Unicode strings encoded as UTF-8. These are convenience functions to update both the multibyte and wide character strings at the same time.</dd>
</dl>
<p>The sourcepath is a pure filesystem concept and never stored in an archive directly.</p>
<p>For that reason, it is only available as multibyte string. The link path is a convenience function for conditionally setting hardlink or symlink destination. It doesn't have a corresponding get accessor function.</p>
<p><code>archive_entry_set_XXX</code>() is an alias for <code>archive_entry_copy_XXX</code>().</p> <h2>SEE ALSO</h2>
<p>archive_entry(3), libarchive(3)</p>
