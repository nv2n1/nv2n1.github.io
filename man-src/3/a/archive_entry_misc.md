---
title: "archive_entry_misc(3)"
name: "archive_entry_misc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_entry_misc/"
description: "archive_entry_symlink_type, archive_entry_set_symlink_type – miscellaneous functions for manipulating properties of archive_entry"
---

<p><code>archive_entry_symlink_type</code>, <code>archive_entry_set_symlink_type</code> – miscellaneous functions for manipulating properties of archive_entry</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive_entry.h&gt;
int
archive_entry_symlink_type(struct archive_entry *a);
void
archive_entry_set_symlink_type(struct archive_entry *a, int);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>archive_entry_symlink_type</code>() returns and the function <code>archive_entry_set_symlink_type</code>() sets the type of the symbolic link stored in an archive entry. These functions have special meaning on operating systems that support multiple symbolic link types (e.g. Microsoft Windows).</p>
<p>Supported values are:</p>
<dl> 
<dt>AE_SYMLINK_TYPE_UNDEFINED</dt> 
<dd>Symbolic link target type is not defined (default on unix systems)</dd> 
<dt>AE_SYMLINK_TYPE_FILE</dt> 
<dd>Symbolic link points to a file</dd> 
<dt>AE_SYMLINK_TYPE_DIRECTORY</dt> 
<dd>Symbolic link points to a directory</dd>
</dl> <h2>SEE ALSO</h2>
<p>archive_entry(3), archive_entry_paths(3), archive_entry_stat(3), libarchive(3)</p>
