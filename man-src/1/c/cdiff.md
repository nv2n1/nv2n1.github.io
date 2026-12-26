---

title: "cdiff(1)"
name: "cdiff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdiff/"
description: "cdiff – a wrapper tool for colordiff"
---

<p>cdiff – a wrapper tool for colordiff</p> <h2>SYNOPSIS</h2>
<pre><code>cdiff {URL|FILE}</code></pre><h2>DESCRIPTION</h2>
<p>cdiff is a wrapper for colordiff and will add colour to a diff given in a URL or a file, e.g.</p>
 <pre>cdiff http://some.url.com/foo/thing.patch</pre> <p>It also adds support for reading gzip, bzip2, xz, and lzma compressed diffs, and like colordiff, also supports reading diffs from standard input if URL or a filename is not specified. cdiff pipes colordiff's output through less -R.</p> <h2>SEE ALSO</h2>
<p>cdiff is part of the colordiff package, which should be consulted for further reference.</p> <h2>AUTHORS</h2>
<p><b>Ville Skyttä</b></p>
<p>cdiff author</p>
<p><b>Dave Ewart</b></p>
<p>colordiff author, packager for colordiff/cdiff</p>
