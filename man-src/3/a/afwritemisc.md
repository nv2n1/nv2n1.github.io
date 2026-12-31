---
title: "afwritemisc(3)"
name: "afwritemisc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afwritemisc/"
description: "afReadMisc, afWriteMisc, afSeekMisc – access miscellaneous metadata in an audio file"
---

<p>afReadMisc, afWriteMisc, afSeekMisc – access miscellaneous metadata in an audio file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
int afReadMisc (AFfilehandle file, int miscid, void *buffer, int nbytes);
int afWriteMisc (AFfilehandle file, int miscid, const void *buffer, int nbytes);
int afSeekMisc (AFfilehandle file, int miscid, int offbytes);</code></pre><h2>DESCRIPTION</h2>
<p>afReadMisc reads up to <i>nbytes</i> from the miscellaneous data chunk identified by <i>miscid</i> in <i>file</i>.</p>
<p>afWriteMisc writes up to <i>nbytes</i> to the miscellaneous data chunk identified by <i>miscid</i> in <i>file</i>.</p>
<p>afSeekMisc changes the current offset within the miscellaneous data chunk identified by <i>miscid</i> to the offset <i>offbytes</i>.</p> <h2>RETURN VALUE</h2>
<p>afReadMisc returns the number of bytes read from the specified miscellaneous chunk into the buffer referred to by <i>buffer</i>.</p>
<p>afWriteMisc returns the number of bytes written to the specified miscellaneous chunk from the buffer referred to by <i>buffer</i>.</p>
<p>afSeekMisc returns the new location of the logical data pointer as measured as an offset in bytes from the beginning of the miscellaneous chunk’s data area.</p> <h2>ERRORS</h2>
<p>afReadMisc, afWriteMisc, and afSeekMisc can produce the following error codes:</p>

<p>• AF_BAD_READ</p>

<p>• AF_BAD_WRITE</p>

<p>• AF_BAD_MISCSEEK</p>

<p>• AF_BAD_MISCID</p>

<p>• AF_BAD_TRACKID</p>

<p>• AF_BAD_FILEHANDLE</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>
