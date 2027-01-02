---
title: "fs_apropos(1)"
name: "fs_apropos"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_apropos/"
description: "fs_apropos – Displays each help entry containing a keyword string"
---

<p>fs_apropos – Displays each help entry containing a keyword string</p> <h2>SYNOPSIS</h2>
<p>fs apropos -topic &lt;help string&gt; [-help]</p><p>fs ap -t &lt;help string&gt; [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs apropos</b> command displays the first line of the online help entry for any <b>fs</b> command that has in its name or short description the string specified by the <b>-topic</b> argument.</p>
<p>To display the syntax for a command, use the <b>fs help</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-topic</b> &lt;<i>help string</i>&gt;</dt> 
<dd>Specifies the keyword string to match, in lowercase letters only. If the string is more than a single word, surround it with double quotes (&quot;&quot;) or other delimiters.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The first line of a command's online help entry names it and briefly describes its function. This command displays the first line for any <b>fs</b> command where the string specified with the <b>-topic</b> argument is part of the command name or first line.</p> <h2>EXAMPLES</h2>
<p>The following command lists all fs commands that include the word &quot;cache&quot; in their names or short online descriptions:</p>

<pre>   % fs apropos cache
   setcachesize: set cache size
   flush: flush file from cache
   getcacheparms: get cache usage info
   monitor: set cache monitor host address
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs</b>(1), <b>fs_help</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
