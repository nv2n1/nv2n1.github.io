---
title: "fstrace_setlog(8)"
name: "fstrace_setlog"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fstrace_setlog/"
description: "fstrace_setlog – Sets the size of a trace log"
---

<p>fstrace_setlog – Sets the size of a trace log</p> <h2>SYNOPSIS</h2>
<p>fstrace setlog [-log &lt;log name&gt;+] -buffersize &lt;1-kilobyte units&gt; [-help]</p><p>fstrace setl [-l &lt;log name&gt;+] -b &lt;1-kilobyte units&gt; [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fstrace setlog</b> command defines the number of kilobytes of kernel memory allocated for the &quot;cmfx&quot; trace log. If kernel memory is currently allocated, the command clears the current log and creates a new log buffer of the specified size.</p>
<p>To display the current defined size of the log buffer, issue the <b>fstrace</b> <b>lslog</b> command with the <b>-long</b> argument. To control whether the indicated amount of space is actually allocated, use the <b>fstrace setset</b> command to set the status of the &quot;cm&quot; event set; to display the event set's status, use the <b>fstrace lsset</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-log</b> &lt;<i>log name</i>&gt;+</dt> 
<dd>Names trace log for which to set the size. The only acceptable value is &quot;cmfx&quot;, which is also the default if this argument is omitted.</dd> 
<dt><b>-buffersize</b> &lt;<i>1-kilobyte units</i>&gt;</dt> 
<dd>Specifies the number of 1-kilobyte blocks of kernel memory to allocate for the trace log.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command allocated 80 KB of kernel memory for the &quot;cmfx&quot; trace log:</p>

<pre>   # fstrace setlog -log cmfx -buffersize 80
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fstrace</b>(8), <b>fstrace_lslog</b>(8), <b>fstrace_lsset</b>(8), <b>fstrace_setset</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
