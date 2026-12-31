---
title: "afnewfilesetup(3)"
name: "afnewfilesetup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afnewfilesetup/"
description: "afNewFileSetup – create and initialize a new AFfilesetup structure"
---

<p>afNewFileSetup – create and initialize a new AFfilesetup structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
AFfilesetup afNewFileSetup(void);</code></pre><h2>RETURN VALUE</h2>
<p>afNewFileSetup returns, upon success, a valid AFfilesetup structure.</p>
<p>Upon failure, afNewFileSetup returns a null AFfilesetup. This case should only occur when no memory is available.</p> <h2>DESCRIPTION</h2>
<p>The opaque AFfilesetup structure returned by afNewFileSetup can be used to specify parameters for a file to be opened for writing by <b><a href="/docs/linux/man/3-afopenfile/">afOpenFile</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-afopenfile/">afOpenFile</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>
