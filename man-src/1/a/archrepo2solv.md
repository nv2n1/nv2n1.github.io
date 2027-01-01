---
title: "archrepo2solv(1)"
name: "archrepo2solv"
section: "1"
letter: "a"
url: "/docs/linux/man/1-archrepo2solv/"
description: "archrepo2solv – convert files in Arch repository format into a solv file"
---

<p>archrepo2solv – convert files in Arch repository format into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>archrepo2solv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The archrepo2solv tool reads Arch Linux repository data (<b>core.db</b>) from stdin, and writes it as solv file to standard output.</p>
<p><b>-l</b> <i>DATABASEDIR</i></p>
<p>Instead of reading from standard input, scan the specified directory for package meta files. Set <i>DATABASEDIR</i> to <b>/var/lib/pacman/local</b> to scan the installed packages.</p> <h2>SEE ALSO</h2>
<p>pacman(8)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
