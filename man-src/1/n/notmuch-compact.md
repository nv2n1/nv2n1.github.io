---
title: "notmuch-compact(1)"
name: "notmuch-compact"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-compact/"
description: "notmuch-compact – compact the notmuch database"
---

<p>notmuch-compact – compact the notmuch database</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch compact [--quiet] [--backup=&lt;directory&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>compact</b> command can be used to compact the notmuch database. This can both reduce the space required by the database and improve lookup performance.</p>
<p>The compacted database is built in a temporary directory and is later moved into the place of the origin database. The original uncompacted database is discarded, unless the <b>--backup=</b>&lt;directory&gt; option is used.</p>
<p>Note that the database write lock will be held during the compaction process (which may be quite long) to protect data integrity.</p>
<p>Supported options for <b>compact</b> include</p> <dl> 
<dt><b>--backup=&lt;directory&gt;</b></dt> 
<dd>Save the current database to the given directory before replacing it with the compacted database. The backup directory must not exist and it must reside on the same mounted filesystem as the current database.</dd>
</dl><dl> 
<dt><b>--quiet</b></dt> 
<dd>Do not report database compaction progress to stdout.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-count, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
