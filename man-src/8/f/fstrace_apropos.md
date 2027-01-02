---
title: "fstrace_apropos(8)"
name: "fstrace_apropos"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fstrace_apropos/"
description: "fstrace_apropos – Displays each help entry containing a keyword string"
---

<p>fstrace_apropos – Displays each help entry containing a keyword string</p> <h2>SYNOPSIS</h2>
<p>fstrace apropos -topic &lt;help string&gt; [-help]</p><p>fstrace a -t &lt;help string&gt; [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fstrace apropos</b> command displays the first line of the online help entry for any <b>fstrace</b> command that contains in its name or short description the string specified with the <b>-topic</b> argument.</p>
<p>To display a command's complete syntax, use the <b>fstrace help</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-topic</b> &lt;<i>help string</i>&gt;</dt> 
<dd>Specifies the keyword string to match, in lowercase letters only. If the string is more than a single word, surround it with double quotes (&quot;&quot;) or other delimiters.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The first line of a command's online help entry names it and briefly describes its function. This command displays the first line for any <b>fstrace</b> command where the string specified with the <b>-topic</b> argument is part of the command name or first line.</p> <h2>EXAMPLES</h2>
<p>The following command lists all <b>fstrace</b> commands that include the word &quot;set&quot; in their names or short descriptions:</p>

<pre>   % fstrace apropos set
   clear: clear logs by logname or by event set
   lsset: list available event sets
   setlog: set the size of a log
   setset: set state of event sets
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fstrace</b>(8), <b>fstrace_help</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
