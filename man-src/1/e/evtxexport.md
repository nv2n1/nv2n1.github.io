---
title: "evtxexport(1)"
name: "evtxexport"
section: "1"
letter: "e"
url: "/docs/linux/man/1-evtxexport/"
description: "evtxexport – exports items stored in a Windows XML EventViewer Log (EVTX) file"
---

<p><code>evtxexport</code> – exports items stored in a Windows XML EventViewer Log (EVTX) file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>evtxexport</code></td> <td>[<code>-c</code> <var>codepage</var>] [<code>-f</code> <var>format</var>] [<code>-l</code> <var>log_file</var>] [<code>-m</code> <var>mode</var>] [<code>-p</code> <var>message_files_path</var>] [<code>-r</code> <var>registy_files_path</var>] [<code>-s</code> <var>system_file</var>] [<code>-S</code> <var>software_file</var>] [<code>-t</code> <var>event_log_type</var>] [<code>-hTvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>evtxexport</code> is a utility to export items stored in a Windows XML EventViewer Log (EVTX) file</p>
<p><code>evtxexport</code> is part of the <code>libevtx</code> package. <code>libevtx</code> is a library to access the Windows XML EventViewer Log (EVTX) file</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>codepage</var></dt> 
<dd>specify the codepage of ASCII strings, options: ascii, windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252 (default), windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>output format, options: xml, text (default)</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-l</code> <var>log_file</var></dt> 
<dd>specify the file in which to log information about the exported items</dd> 
<dt><code>-m</code> <var>mode</var></dt> 
<dd>export mode, option: all, items (default), recovered 'all' exports the (allocated) items and recovered items, 'items' exports the (allocated) items and 'recovered' exports the recovered items</dd> 
<dt><code>-p</code> <var>message_files_path</var></dt> 
<dd>search PATH for the resource files (default is the current working directory)</dd> 
<dt><code>-r</code> <var>registy_files_path</var></dt> 
<dd>name of the directory containing the SOFTWARE and SYSTEM (Windows) Registry file</dd> 
<dt><code>-s</code> <var>system_file</var></dt> 
<dd>filename of the SYSTEM (Windows) Registry file This option overrides the path provided by -r</dd> 
<dt><code>-S</code> <var>software_file</var></dt> 
<dd>filename of the SOFTWARE (Windows) Registry file This option overrides the path provided by -r</dd> 
<dt><code>-t</code> <var>event_log_type</var></dt> 
<dd>event log type, options: application, security, system if not specified the event log type is determined based on the filename.</dd> 
<dt><code>-T</code></dt> 
<dd>use event template definitions to parse the event record data</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># evtxexport evtxexport -p c/ -r c/Windows/System32/config/ c/Windows/System32/winevt/Logs/Apllication.Evtx
evtxexport 20120910

</pre>
<p><code>...</code></p> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libevtx/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>evtxinfo(1)</p>
