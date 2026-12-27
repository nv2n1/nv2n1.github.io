---
title: "archive_entry(3)"
name: "archive_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_entry/"
description: "archive_entry_clear, archive_entry_clone, archive_entry_free, archive_entry_new – functions for managing archive entry descriptions"
---

<p><code>archive_entry_clear</code>, <code>archive_entry_clone</code>, <code>archive_entry_free</code>, <code>archive_entry_new</code> – functions for managing archive entry descriptions</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive_entry.h&gt;
struct archive_entry *
archive_entry_clear(struct archive_entry *);
struct archive_entry *
archive_entry_clone(struct archive_entry *);
void
archive_entry_free(struct archive_entry *);
struct archive_entry *
archive_entry_new(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create and manipulate data objects that represent entries within an archive. You can think of a struct archive_entry as a heavy-duty version of struct stat: it includes everything from struct stat plus associated pathname, textual group and user names, etc. These objects are used by libarchive(3) to represent the metadata associated with a particular entry in an archive.</p> <h3>Create and Destroy</h3>
<p>There are functions to allocate, destroy, clear, and copy <var>archive_entry</var> objects:</p>
<dl> 
<dt><code>archive_entry_clear</code>()</dt> 
<dd>Erases the object, resetting all internal fields to the same state as a newly-created object. This is provided to allow you to quickly recycle objects without thrashing the heap.</dd> 
<dt><code>archive_entry_clone</code>()</dt> 
<dd>A deep copy operation; all text fields are duplicated.</dd> 
<dt><code>archive_entry_free</code>()</dt> 
<dd>Releases the struct archive_entry object.</dd> 
<dt><code>archive_entry_new</code>()</dt> 
<dd>Allocate and return a blank struct archive_entry object.</dd>
</dl> <h3>Function groups</h3>
<p>Due to high number of functions, the accessor functions can be found in man pages grouped by the purpose.</p>
<dl> 
<dt>archive_entry_acl(3)</dt> 
<dd>Access Control List manipulation</dd> 
<dt>archive_entry_paths(3)</dt> 
<dd>Path name manipulation</dd> 
<dt>archive_entry_perms(3)</dt> 
<dd>User, group and mode manipulation</dd> 
<dt>archive_entry_stat(3)</dt> 
<dd>Functions not in the other groups and copying to/from <var>struct stat</var>.</dd> 
<dt>archive_entry_time(3)</dt> 
<dd>Time field manipulation</dd>
</dl>
<p>Most of the functions set or read entries in an object. Such functions have one of the following forms:</p>
<dl> 
<dt><code>archive_entry_set_XXXX</code>()</dt> 
<dd>Stores the provided data in the object. In particular, for strings, the pointer is stored, not the referenced string.</dd> 
<dt><code>archive_entry_copy_XXXX</code>()</dt> 
<dd>As above, except that the referenced data is copied into the object.</dd> 
<dt><code>archive_entry_XXXX</code>()</dt> 
<dd>Returns the specified data. In the case of strings, a const-qualified pointer to the string is returned.</dd>
</dl><p>String data can be set or accessed as wide character strings or normal <var>char</var> strings. The functions that use wide character strings are suffixed with <code>_w</code>. Note that these are different representations of the same data: For example, if you store a narrow string and read the corresponding wide string, the object will transparently convert formats using the current locale. Similarly, if you store a wide string and then store a narrow string for the same data, the previously-set wide string will be discarded in favor of the new data.</p><h2>SEE ALSO</h2>
<p>archive_entry_acl(3), archive_entry_paths(3), archive_entry_perms(3), archive_entry_time(3), libarchive(3)</p> <h2>HISTORY</h2>
<p>The <code>libarchive</code> library first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>libarchive</code> library was written by Tim Kientzle ⟨kientzle@acm.org⟩.</p>
