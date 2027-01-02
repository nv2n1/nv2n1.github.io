---
title: "fstrace_lslog(8)"
name: "fstrace_lslog"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fstrace_lslog/"
description: "fstrace_lslog – Displays information about a log"
---

<p>fstrace_lslog – Displays information about a log</p> <h2>SYNOPSIS</h2>
<p>fstrace lslog [-set &lt;set name&gt;+] [-log &lt;log name&gt;] [-long] [-help]</p><p>fstrace lsl [-s &lt;set name&gt;+] [-log &lt;log name&gt;] [-lon] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fstrace lslog</b> command reports whether the &quot;cmfx&quot; log is available for use. If the <b>-long</b> argument is included, the output reports the log's defined size, and whether that amount of space is currently allocated in kernel memory or not.</p>
<p>To change the &quot;cmfx&quot; trace log's size, use the <b>fstrace setlog</b> command. To display or set whether space is allocated for it in kernel memory, use the <b>fstrace lsset</b> or <b>fstrace setset</b> command to display or set the state of the corresponding &quot;cm&quot; event set, respectively.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-set</b> &lt;<i>set name</i>&gt;+</dt> 
<dd>Names the event set for which to display information about the corresponding trace log. The only acceptable value is &quot;cm&quot; (for which the associated trace log is &quot;cmfx&quot;). Provide either this argument or the <b>-log</b> argument, or omit both to display information about the &quot;cmfx&quot; log by default.</dd> 
<dt><b>-log</b> &lt;<i>log name</i>&gt;</dt> 
<dd>Names the trace log about which to report. The only acceptable value is &quot;cmfx&quot;. Provide either this argument or the <b>-set</b> argument, or omit both to report on the &quot;cmfx&quot; log by default.</dd> 
<dt><b>-long</b></dt> 
<dd>Reports the defined size of the log in kilobyte units and whether that amount of space is currently allocated in kernel memory.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>By default, the <b>fstrace lslog</b> command displays only the name of the available log, &quot;cmfx&quot;, in the following format:</p>

<pre>   Available logs:
   cmfx
</pre>
<p>When the <b>-long</b> flag is included, the output also reports the defined size of the log in kilobytes, and whether or not that amount of space is currently allocated in kernel memory, in the following format:</p>

<pre>   Available logs:
   cmfx : &lt;log_size&gt; kbytes (allocated | unallocated)
</pre>
<p>The &quot;allocated&quot; state indicates that the indicated number of kilobytes is reserved for the &quot;cmfx&quot; trace log in kernel memory. The &quot;cm&quot; event set's state is either &quot;active&quot; or &quot;inactive&quot;, as reported by the <b>fstrace</b> <b>lsset</b> command, and set by the <b>fstrace setset</b> command's <b>-active</b> or <b>-inactive</b> flags respectively.</p>
<p>The &quot;unallocated&quot; state indicates that no kernel memory is currently reserved for the &quot;cmfx&quot; trace log. The <b>cm</b> event set's state is &quot;dormant&quot;, as reported by the <b>fstrace lsset</b> command and set by the <b>fstrace setset</b> command's <b>-dormant</b> flag. If the event set's state is later changed to active or inactive, the number of kilobytes indicated as &lt;log_size&gt; are again allocated in kernel memory.</p> <h2>EXAMPLES</h2>
<p>The following example uses the -long flag to display information about the &quot;cmfx&quot; log:</p>

<pre>   # fstrace lslog -log cmfx -long
   Available logs:
   cmfx : 60 kbytes (allocated)
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fstrace</b>(8), <b>fstrace_lsset</b>(8), <b>fstrace_setlog</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
