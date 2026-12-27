---
title: "archive_entry_time(3)"
name: "archive_entry_time"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_entry_time/"
description: "archive_entry_atime, archive_entry_atime_nsec, archive_entry_atime_is_set, archive_entry_set_atime, archive_entry_unset_atime, archive_entry_birthtime, archive_entry_birthtime_nsec, archive_entry_birthtime_is_set, archive_entry_set_birthtime, archive_entry_unset_birthtime, archive_entry_ctime, archive_entry_ctime_nsec, archive_entry_ctime_is_set, archive_entry_set_ctime, archive_entry_unset_ctime, archive_entry_mtime, archive_entry_mtime_nsec, archive_entry_mtime_is_set, archive_entry_set_mtime, archive_entry_unset_mtime – functions for manipulating times in archive entry descriptions"
---

<p><code>archive_entry_atime</code>, <code>archive_entry_atime_nsec</code>, <code>archive_entry_atime_is_set</code>, <code>archive_entry_set_atime</code>, <code>archive_entry_unset_atime</code>, <code>archive_entry_birthtime</code>, <code>archive_entry_birthtime_nsec</code>, <code>archive_entry_birthtime_is_set</code>, <code>archive_entry_set_birthtime</code>, <code>archive_entry_unset_birthtime</code>, <code>archive_entry_ctime</code>, <code>archive_entry_ctime_nsec</code>, <code>archive_entry_ctime_is_set</code>, <code>archive_entry_set_ctime</code>, <code>archive_entry_unset_ctime</code>, <code>archive_entry_mtime</code>, <code>archive_entry_mtime_nsec</code>, <code>archive_entry_mtime_is_set</code>, <code>archive_entry_set_mtime</code>, <code>archive_entry_unset_mtime</code> – functions for manipulating times in archive entry descriptions</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive_entry.h&gt;
time_t
archive_entry_atime(struct archive_entry *a);
long
archive_entry_atime_nsec(struct archive_entry *a);
int
archive_entry_atime_is_set(struct archive_entry *a);
void
archive_entry_set_atime(struct archive_entry *a, time_t sec, long nanosec);
void
archive_entry_unset_atime(struct archive_entry *a);
time_t
archive_entry_birthtime(struct archive_entry *a);
long
archive_entry_birthtime_nsec(struct archive_entry *a);
int
archive_entry_birthtime_is_set(struct archive_entry *a);
void
archive_entry_set_birthtime(struct archive_entry *a, time_t sec, long nanosec);
void
archive_entry_unset_birthtime(struct archive_entry *a);
time_t
archive_entry_ctime(struct archive_entry *a);
long
archive_entry_ctime_nsec(struct archive_entry *a);
int
archive_entry_ctime_is_set(struct archive_entry *a);
void
archive_entry_set_ctime(struct archive_entry *a, time_t sec, long nanosec);
void
archive_entry_unset_ctime(struct archive_entry *a);
time_t
archive_entry_mtime(struct archive_entry *a);
long
archive_entry_mtime_nsec(struct archive_entry *a);
int
archive_entry_mtime_is_set(struct archive_entry *a);
void
archive_entry_set_mtime(struct archive_entry *a, time_t sec, long nanosec);
void
archive_entry_unset_mtime(struct archive_entry *a);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create and manipulate the time fields in an <var>archive_entry</var>. Supported time fields are atime (access time), birthtime (creation time), ctime (last time an inode property was changed) and mtime (modification time).</p>
<p>libarchive(3) provides a high-resolution interface. The timestamps are truncated automatically depending on the archive format (for archiving) or the filesystem capabilities (for restoring).</p>
<p>All timestamp fields are optional. The <code>XXX_unset</code>() functions can be used to mark the corresponding field as missing. The current state can be queried using <code>XXX_is_set</code>(). Unset time fields have a second and nanosecond field of 0.</p> <h2>SEE ALSO</h2>
<p>archive_entry(3), libarchive(3)</p> <h2>HISTORY</h2>
<p>The <code>libarchive</code> library first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>libarchive</code> library was written by Tim Kientzle ⟨kientzle@acm.org⟩.</p>
