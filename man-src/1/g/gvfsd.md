---

title: "gvfsd(1)"
name: "gvfsd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gvfsd/"
description: "gvfsd – Main daemon for gvfs"
---

<p>gvfsd – Main daemon for gvfs</p> <h2>SYNOPSIS</h2>
<pre><code>gvfsd [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gvfsd</b> is the main daemon for the gvfs virtual filesystem. It provides the <i>org.gtk.vfs.Daemon</i> name on the session bus. gvfsd is autostarted by GIO clients if it is not running.</p>
<p>The primary task of <b>gvfsd</b> is to act as a mount tracker/manager. It spawns new backends when requested and keeps track of their lifecycle, maintaining a list of active mounts and creates direct connections to them.</p>
<p>Since gvfs backends are running as children of the gvfsd process, it is possible to start gvfsd in a terminal and set environment variables to get debug output from individual backends.</p>
<p><b>gvfsd</b> also starts the <b><a href="/docs/linux/man/1-gvfsd-fuse/">gvfsd-fuse</a></b>(1), and provides it the mount point where the fuse file system should be mounted.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>--version</b></p>
<p>Shows the version number and exits.</p>
<p><b>-r</b>, <b>--replace</b></p>
<p>Replace the currently running gvfsd instance.</p>
<p><b>--no-fuse</b></p>
<p>Don't start the fuse filesystem.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debug output.</p> <h2>ENVIRONMENT</h2>
<p><b>GVFS_DISABLE_FUSE</b></p>
<p>If this environment variable is set, gvfsd will not start the fuse filesystem.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gvfs/">gvfs</a></b>(7), <b><a href="/docs/linux/man/1-gvfsd-fuse/">gvfsd-fuse</a></b>(1)</p>
