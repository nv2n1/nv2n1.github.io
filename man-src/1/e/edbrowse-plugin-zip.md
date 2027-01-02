---
title: "edbrowse-plugin-zip(1)"
name: "edbrowse-plugin-zip"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edbrowse-plugin-zip/"
description: "edbrowse-plugin-zip – browse the contents of a zip archive in edbrowse"
---

<p>edbrowse-plugin-zip – browse the contents of a zip archive in edbrowse</p> <h2>SYNOPSIS</h2>
<pre><code>edbrowse-plugin-zip zipfile[path]</code></pre><h2>DESCRIPTION</h2>
<p><b>edbrowse-plugin-zip</b> is a helper invoked by <b>edbrowse</b>(1) through the plugin config fragments installed in <i>/usr/share/edbrowse/plugins</i>. It is not normally run by hand.</p>
<p>Given a zip archive it writes an HTML directory listing to standard output, in which each member is an anchor whose URL is the archive followed by the path inside it. Following such a link runs the script again with that path appended, which extracts and emits the member, so an archive can be navigated as if it were a small web site. Paths are percent-encoded and HTML-escaped on the way out and decoded again on the way back in.</p> <h2>EXIT STATUS</h2>
<p>Non-zero if called with other than exactly one argument, or if the archive cannot be read.</p> <h2>SEE ALSO</h2>
<p><b>edbrowse</b>(1), <b><a href="/docs/linux/man/1-unzip/">unzip</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written for the Debian distribution.</p>
