---

title: "flatpak-document-info(1)"
name: "flatpak-document-info"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-document-info/"
description: "flatpak-document-info – Show information about exported files"
---

<p>flatpak-document-info – Show information about exported files</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak document-info [OPTION...] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Shows information about an exported file, such as the document id, the fuse path, the original location in the filesystem, and the per-application permissions.</p>
<p>FILE can either be a file in the fuse filesystem at /run/user/$UID/doc/, or a file anywhere else.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak document-info ~/Sources/gtk/gail-3.0.pc</b></p>
 <pre>id: dd32c34a
path: /run/user/1000/doc/dd32c34a/gail-3.0.pc
origin: /home/mclasen/Sources/gtk/gail-3.0.pc
permissions:
        org.gnome.gedit read, write</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-document-export/">flatpak-document-export</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-document-unexport/">flatpak-document-unexport</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-documents/">flatpak-documents</a></b>(1)</p>
