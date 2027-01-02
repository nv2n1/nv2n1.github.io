---
title: "fileop(1)"
name: "fileop"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fileop/"
description: "fileop – benchmark file operations"
---

<p>fileop – benchmark file operations</p>
 <h2>SYNOPSIS</h2>
<pre><code>fileop [-f X ]|[-l # -u #] [-s Y] [-t] [-v] [-e] [-b] -[w]</code></pre><h2>DESCRIPTION</h2>
<p>Create a number of temporary files, then benchmark file operations on them. Given a force factor X (see option -f), X directories are created in the current directory. In each created directory, X subdirectories are created. Finally, in each of the X^2 subdirectories, X files are created, for a total of X^3 files. The files are 1 byte, unless specified otherwise using -s.</p>
<p>Command arguments</p>
<p><b>-f</b> # Force factor. X^3 files will be created and removed.</p>
<p><b>-l</b> # Lower limit on the value of the Force factor.</p>
<p><b>-u</b> # Upper limit on the value of the Force factor.</p>
<p><b>-s</b> # Optional. Sets filesize for the create/write.</p>
<p><b>-t</b> # Verbose output option.</p>
<p><b>-v</b> # Version information.</p>
<p><b>-e</b> # Excel importable format.</p>
<p><b>-b</b> Output best case results</p>
<p><b>-w</b> Output worst case results</p>
