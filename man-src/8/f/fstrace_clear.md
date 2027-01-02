---
title: "fstrace_clear(8)"
name: "fstrace_clear"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fstrace_clear/"
description: "fstrace_clear – Clears the trace log"
---

<p>fstrace_clear – Clears the trace log</p> <h2>SYNOPSIS</h2>
<p>fstrace clear [-set &lt;set name&gt;+] [-log &lt;log name&gt;+] [-help]</p><p>fstrace c [-s &lt;set name&gt;+] [-l &lt;log name&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fstrace clear</b> command erases the contents of the trace log from kernel memory, but leaves kernel memory allocated for the log.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-set</b> &lt;<i>set name</i>&gt;+</dt> 
<dd>Names the event set for which to clear the associated trace log. The only acceptable value is &quot;cm&quot; (for which the associated trace log is &quot;cmfx&quot;). Provide either this argument or the <b>-log</b> argument, or omit both to clear the &quot;cmfx&quot; log by default.</dd> 
<dt><b>-log</b> &lt;<i>log name</i>&gt;+</dt> 
<dd>Names the trace log to clear. The only acceptable value is &quot;cmfx&quot;. Provide either this argument or the <b>-set</b> argument, or omit both to clear the &quot;cmfx&quot; log by default.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command clears the &quot;cmfx&quot; trace log on the local machine:</p>

<pre>   # fstrace clear
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fstrace</b>(8), <b>fstrace_lslog</b>(8), <b>fstrace_lsset</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
