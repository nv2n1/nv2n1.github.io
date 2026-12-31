---

title: "gvfsd-fuse(1)"
name: "gvfsd-fuse"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gvfsd-fuse/"
description: "gvfsd-fuse – Fuse daemon for gvfs"
---

<p>gvfsd-fuse – Fuse daemon for gvfs</p> <h2>SYNOPSIS</h2>
<pre><code>gvfsd-fuse PATH</code></pre><h2>DESCRIPTION</h2>
<p><b>gvfsd-fuse</b> maintains a fuse mount to make gvfs backends available to POSIX applications. The mount point for the fuse filesystem is provided by the [PATH] argument.</p>
<p><b>gvfsd-fuse</b> is normally started by <b><a href="/docs/linux/man/1-gvfsd/">gvfsd</a></b>(1). In this case, the mount point is <b>$XDG_RUNTIME_DIR</b>/gvfs or <b>$HOME</b>/.gvfs.</p> <h2>OPTIONS</h2>
<p><b>-d</b></p>
<p>Enable fuse debug output. This implies <b>-f</b>.</p>
<p><b>-f</b></p>
<p>Run in the foreground.</p>
<p><b>-s</b></p>
<p>Run single-threaded.</p>
<p><b>-o OPTION</b></p>
<p>Set a fuse-specific option. See the fuse documentation for a list of these.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gvfs/">gvfs</a></b>(7)</p>
