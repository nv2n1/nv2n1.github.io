---

title: "flatpak-document-unexport(1)"
name: "flatpak-document-unexport"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-document-unexport/"
description: "flatpak-document-unexport – Stop exporting a file"
---

<p>flatpak-document-unexport – Stop exporting a file</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak document-unexport [OPTION...] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Removes the document id for the file from the document portal. This will make the document unavailable to all sandboxed applications.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--doc-id</b></p>
<p>Interpret FILE as a document ID rather than a file path. This is useful for example when the file has been deleted.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-document-export/">flatpak-document-export</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-document-info/">flatpak-document-info</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-documents/">flatpak-documents</a></b>(1)</p>
