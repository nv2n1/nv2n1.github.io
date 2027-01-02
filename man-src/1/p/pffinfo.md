---
title: "pffinfo(1)"
name: "pffinfo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pffinfo/"
description: "pffinfo – determines information about a Personal Folder File (OST, PAB and PST)"
---

<p><code>pffinfo</code> – determines information about a Personal Folder File (OST, PAB and PST)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pffinfo</code></td> <td>[<code>-c</code> <var>codepage</var>] [<code>-ahvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pffinfo</code> is a utility to determine information about a Personal Folder File (OST, PAB and PST)</p>
<p><code>pffinfo</code> is part of the <code>libpff</code> package. <code>libpff</code> is a library to access the Personal Folder File (OST, PAB and PST) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>shows allocation information</dd> 
<dt><code>-c</code> <var>codepage</var></dt> 
<dd>specify the codepage of ASCII strings, options: ascii, windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252 (default), windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># pffinfo -a file.pst
pffinfo 20110107

Personal Folder File information:
	File size:		271360 bytes
	File content type:	Personal Storage Tables (PST)
	File type:		64-bit
	Encryption type:	compressible

Message store:
	Folders:		Subtree, Wastbox, Finder
	Password checksum:	N/A

Unallocated index node blocks:
	00018944 (0x00004a00) - 00020480 (0x00005000) size: 1536
</pre>
<p><code>...</code></p><p>01051648 (0x00100c00) - 01052160 (0x00100e00) size: 512 Unallocated data blocks: 00025024 (0x000061c0) - 00025536 (0x000063c0) size: 512</p><p><code>...</code></p><p>01353664 (0x0014a7c0) - 01541120 (0x00178400) size: 187456</p> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libpff/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2023, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>pffexport(1)</p>
