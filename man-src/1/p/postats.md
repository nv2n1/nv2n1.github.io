---
title: "postats(1)"
name: "postats"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postats/"
description: "postats – summarize translation progress of gettext po files"
---

<p>postats – summarize translation progress of gettext po files</p> <h2>SYNOPSIS</h2>
<pre><code>postats [-f] [FILENAME ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>postats</b> is a simple shell script, which uses <b>potool</b>(1) and <b><a href="/docs/linux/man/1-wc/">wc</a></b>(1) displays the count of translated and non-translated entries (with the percentage) in the specified files. If no files are specified, it defaults to all files with extension &quot;.po&quot; in the current directory. It also displays a summary count for all the files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>causes postats do include the counts of fuzzy entries as well.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>potool</b>(1), <b><a href="/docs/linux/man/1-wc/">wc</a></b>(1), <b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1), <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1).</p> <h2>AUTHOR</h2>
<p>postats was written by Zbigniew Chyla and is currently being maintained by Marcin Owsiany &lt;porridge@debian.org&gt;.</p>
