---

title: "uz(1)"
name: "uz"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uz/"
description: "uz – gunzips and extracts a gzip'd tar'd archive"
---

<p>uz – gunzips and extracts a gzip'd tar'd archive</p> <h2>SYNOPSIS</h2>
<pre><code>uz file</code></pre><h2>DESCRIPTION</h2>
<p><b>uz</b> extracts a gzip'd tar'd archive, that is a <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archive compressed with the <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) utility. It is not strictly necessary on Debian GNU/Linux, because the GNU <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) program provides the same capability with the command</p>
<p><b>tar -xzf</b> <i>file</i></p>
<p>but this utility is provided in the mtools package for other platforms and is retained here for completeness.</p>
 <h2>AUTHOR</h2>
<p>Robert King (Robert.King@mailbox.gu.edu.au) wrote this page for the <i>Debian/GNU</i> mtools package.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mtools/">mtools</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-lz/">lz</a></b>(1)</p>
