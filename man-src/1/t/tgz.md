---

title: "tgz(1)"
name: "tgz"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tgz/"
description: "tgz – makes a gzip'd tar archive"
---

<p>tgz – makes a gzip'd tar archive</p> <h2>SYNOPSIS</h2>
<pre><code>tgz [ destination [ source ... ] ]</code></pre><h2>DESCRIPTION</h2>
<p>Make a gzip'd tar archive with the name of the first parameter out of specified files or, if no source files are specified, from everything in the current directory. If the first parameter is omitted as well, the archive will be written to stdout.</p> <h2>BUGS</h2>
<p><b>tgz</b> requires gzip in the user's path. It also needs gnu tar or something close due to use of --exclude, --totals and -S.</p> <h2>AUTHOR</h2>
<p>Filip Van Raemdonck (mechanix@debian.org) wrote this page for the <i>Debian/GNU</i> mtools package.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1)</p>
