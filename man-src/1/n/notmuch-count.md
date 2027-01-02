---
title: "notmuch-count(1)"
name: "notmuch-count"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-count/"
description: "notmuch-count – count messages matching the given search terms"
---

<p>notmuch-count – count messages matching the given search terms</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch count [option ...] &lt;search-term&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Count messages matching the search terms.</p>
<p>The number of matching messages (or threads) is output to stdout.</p>
<p>With no search terms, a count of all messages (or threads) in the database will be displayed.</p>
<p>See notmuch-search-terms for details of the supported syntax for &lt;search-terms&gt;.</p>
<p>Supported options for <b>count</b> include</p> <dl> 
<dt><b>--output=(messages|threads|files)</b></dt> 

</dl> <dl> 
<dt><b>messages</b></dt> 
<dd>Output the number of matching messages. This is the default.</dd> 
<dt><b>threads</b></dt> 
<dd>Output the number of matching threads.</dd> 
<dt><b>files</b></dt> 
<dd>Output the number of files associated with matching messages. This may be bigger than the number of matching messages due to duplicates (i.e. multiple files having the same message-id).</dd>
</dl>
<dl> 
<dt><b>--exclude=(true|false)</b></dt> 
<dd>Specify whether to omit messages matching search.exclude_tags from the count (the default) or not.</dd>
</dl><dl> 
<dt><b>--batch</b></dt> 
<dd>Read queries from a file (stdin by default), one per line, and output the number of matching messages (or threads) to stdout, one per line. On an empty input line the count of all messages (or threads) in the database will be output. This option is not compatible with specifying search terms on the command line.</dd>
</dl><dl> 
<dt><b>--lastmod</b></dt> 
<dd>Append lastmod (counter for number of database updates) and UUID to the output. lastmod values are only comparable between databases with the same UUID.</dd>
</dl><dl> 
<dt><b>--input=&lt;filename&gt;</b></dt> 
<dd>Read input from given file, instead of from stdin. Implies <b>--batch</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-config, notmuch-dump, notmuch-hooks, notmuch-insert, notmuch-new, notmuch-reply, notmuch-restore, notmuch-search, notmuch-search-terms, notmuch-show, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
