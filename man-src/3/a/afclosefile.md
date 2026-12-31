---
title: "afclosefile(3)"
name: "afclosefile"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afclosefile/"
description: "afCloseFile – close an open audio file"
---

<p>afCloseFile – close an open audio file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
int afCloseFile(AFfilehandle file);</code></pre><h2>PARAMETERS</h2>
<p>file is a valid file handle created by <b><a href="/docs/linux/man/3-afopenfile/">afOpenFile</a></b>(3).</p> <h2>DESCRIPTION</h2>
<p>afCloseFile closes the audio file <i>file</i>, updating the file if it was opened for writing.</p> <h2>RETURN VALUE</h2>
<p>afCloseFile returns 0 if the file was closed properly and -1 if an error occurred while closing the file.</p> <h2>ERRORS</h2>
<p>afCloseFile can generate these possible errors:</p>

<p>• AF_BAD_FILEHANDLE</p>

<p>• AF_BAD_LSEEK</p>

<p>• AF_BAD_WRITE</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-afopenfile/">afOpenFile</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>
