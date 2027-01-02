---
title: "evtxinfo(1)"
name: "evtxinfo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-evtxinfo/"
description: "evtxinfo – determines information about a Windows XML EventViewer Log (EVTX) file"
---

<p><code>evtxinfo</code> – determines information about a Windows XML EventViewer Log (EVTX) file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>evtxinfo</code></td> <td>[<code>-c</code> <var>codepage</var>] [<code>-hvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>evtxinfo</code> is a utility to determine information about a Windows XML EventViewer Log (EVTX) file</p>
<p><code>evtxinfo</code> is part of the <code>libevtx</code> package. <code>libevtx</code> is a library to accesss the Windows XML EventViewer Log (EVTX) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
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
<p>None</p> <h2>EXAMPLES</h2> 
<p><code>...</code></p> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libevtx/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;.</p>
