---
title: "archive_entry_linkify(3)"
name: "archive_entry_linkify"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_entry_linkify/"
description: "archive_entry_linkresolver, archive_entry_linkresolver_new, archive_entry_linkresolver_set_strategy, archive_entry_linkresolver_free, archive_entry_linkify – hardlink resolver functions"
---

<p><code>archive_entry_linkresolver</code>, <code>archive_entry_linkresolver_new</code>, <code>archive_entry_linkresolver_set_strategy</code>, <code>archive_entry_linkresolver_free</code>, <code>archive_entry_linkify</code> – hardlink resolver functions</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive_entry.h&gt;
struct archive_entry_linkresolver *
archive_entry_linkresolver_new(void);
void
archive_entry_linkresolver_set_strategy(struct archive_entry_linkresolver *resolver, int format);
void
archive_entry_linkresolver_free(struct archive_entry_linkresolver *resolver);
void
archive_entry_linkify(struct archive_entry_linkresolver *resolver, struct archive_entry **entry, struct archive_entry **sparse);</code></pre><h2>DESCRIPTION</h2>
<p>Programs that want to create archives have to deal with hardlinks. Hardlinks are handled in different ways by the archive formats. The basic strategies are:</p>
<ol> <li>Ignore hardlinks and store the body for each reference (old cpio, zip).</li> <li>Store the body the first time an inode is seen (ustar, pax).</li> <li>Store the body the last time an inode is seen (new cpio).</li>
</ol>
<p>The <code>archive_entry_linkresolver</code> functions help by providing a unified interface and handling the complexity behind the scene.</p>
<p>The <code>archive_entry_linkresolver</code> functions assume that <var>archive_entry</var> instances have valid nlinks, inode and device values. The inode and device value is used to match entries. The nlinks value is used to determined if all references have been found and if the internal references can be recycled.</p>
<p>The <code>archive_entry_linkresolver_new</code>() function allocates a new link resolver. The instance can be freed using <code>archive_entry_linkresolver_free</code>(). All deferred entries are flushed and the internal storage is freed.</p>
<p>The <code>archive_entry_linkresolver_set_strategy</code>() function selects the optimal hardlink strategy for the given format. The format code can be obtained from archive_format(3). The function can be called more than once, but it is recommended to flush all deferred entries first.</p>
<p>The <code>archive_entry_linkify</code>() function is the core of <code>archive_entry_linkresolver</code>. The <code>entry</code>() argument points to the <var>archive_entry</var> that should be written. Depending on the strategy one of the following actions is taken:</p>
<ol> <li>For the simple archive formats <var>*entry</var> is left unmodified and <var>*sparse</var> is set to <code>NULL</code>.</li> <li>For tar like archive formats, <var>*sparse</var> is set to <code>NULL</code>. If <var>*entry</var> is <code>NULL</code>, no action is taken. If the hardlink count of <var>*entry</var> is larger than 1 and the file type is a regular file or symbolic link, the internal list is searched for a matching inode. If such an inode is found, the link count is decremented and the file size of <var>*entry</var> is set to 0 to notify that no body should be written. If no such inode is found, a copy of the entry is added to the internal cache with a link count reduced by one.</li> <li>For new cpio like archive formats a value for <var>*entry</var> of <code>NULL</code> is used to flush deferred entries. In that case <var>*entry</var> is set to an arbitrary deferred entry and the entry itself is removed from the internal list. If the internal list is empty, <var>*entry</var> is set to <code>NULL</code>. In either case, <var>*sparse</var> is set to <code>NULL</code> and the function returns. If the hardlink count of <var>*entry</var> is one or the file type is a directory or device, <var>*sparse</var> is set to <code>NULL</code> and no further action is taken. Otherwise, the internal list is searched for a matching inode. If such an inode is not found, the entry is added to the internal list, both <var>*entry</var> and <var>*sparse</var> are set to <code>NULL</code> and the function returns. If such an inode is found, the link count is decremented. If it remains larger than one, the existing entry on the internal list is swapped with <var>*entry</var> after retaining the link count. The existing entry is returned in <var>*entry</var>. If the link count reached one, the new entry is also removed from the internal list and returned in <var>*sparse</var>. Otherwise <var>*sparse</var> is set to <code>NULL</code>.</li>
</ol>
<p>The general usage is therefore:</p>
<ol> <li>For each new archive entry, call <code>archive_entry_linkify</code>().</li> <li>Keep in mind that the entries returned may have a size of 0 now.</li> <li>If <var>*entry</var> is not <code>NULL</code>, archive it.</li> <li>If <var>*sparse</var> is not <code>NULL</code>, archive it.</li> <li>After all entries have been written to disk, call <code>archive_entry_linkify</code>() with <var>*entry</var> set to <code>NULL</code> and archive the returned entry as long as it is not <code>NULL</code>.</li>
</ol> <h2>RETURN VALUES</h2>
<p><code>archive_entry_linkresolver_new</code>() returns <code>NULL</code> on <a href="/docs/linux/man/3-malloc/">malloc</a>(3) failures.</p> <h2>SEE ALSO</h2>
<p>archive_entry(3)</p>
