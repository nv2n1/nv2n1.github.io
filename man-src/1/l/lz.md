---

title: "lz(1)"
name: "lz"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lz/"
description: "lz – gunzips and shows a listing of a gzip'd tar'd archive"
---

<p>lz – gunzips and shows a listing of a gzip'd tar'd archive</p> <h2>SYNOPSIS</h2>
<pre><code>lz file</code></pre><h2>DESCRIPTION</h2>
<p><b>lz</b> provides a listing of a gzip'd tar'd archive, that is a <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archive compressed with the <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) utility. It is not strictly necessary on Debian GNU/Linux, because the GNU <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) program provides the same capability with the command</p>
<p><b>tar -tzf</b> <i>file</i></p>
<p>but this utility is provided in the mtools package for other platforms and is retained here for completeness.</p>
 <h2>AUTHOR</h2>
<p>Robert King (Robert.King@mailbox.gu.edu.au) wrote this page for the <i>Debian/GNU</i> mtools package.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mtools/">mtools</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-uz/">uz</a></b>(1)</p>
