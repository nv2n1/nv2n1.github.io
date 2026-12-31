---

title: "gvfsd-metadata(1)"
name: "gvfsd-metadata"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gvfsd-metadata/"
description: "gvfsd-metadata – Metadata daemon for gvfs"
---

<p>gvfsd-metadata – Metadata daemon for gvfs</p> <h2>SYNOPSIS</h2>
<pre><code>gvfs-metadata [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gvfsd-metadata</b> is a daemon acting as a write serialiser to the internal gvfs metadata storage. It is autostarted by GIO clients when they make metadata changes. Read operations are done by client-side GIO code directly, and don't require the daemon to be running.</p>
<p>The gvfs metadata capabilities are used by the nautilus file manager, for example.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>--version</b></p>
<p>Shows the version number and exits.</p>
<p><b>-r</b>, <b>--replace</b></p>
<p>Replace the currently running instance.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>FILES</h2>
<p><b>$XDG_DATA_HOME</b>/gvfs-metadata</p>
<p>The directory where the gvfs metadata database files are stored</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gvfs/">gvfs</a></b>(7), <b><a href="/docs/linux/man/1-nautilus/">nautilus</a></b>(1)</p>
