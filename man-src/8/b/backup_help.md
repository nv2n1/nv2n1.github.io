---
title: "backup_help(8)"
name: "backup_help"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_help/"
description: "backup_help – Displays help for backup commands"
---

<p>backup_help – Displays help for backup commands</p> <h2>SYNOPSIS</h2>
<p>backup help [-topic &lt;help string&gt;+] [-admin] [-help]</p><p>backup h [-t &lt;help string&gt;+] [-a] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup help</b> command displays the complete online help entry (short description and syntax statement) for each operation code specified by the <b>-topic</b> argument. If the <b>-topic</b> argument is omitted, the output includes the first line (name and short description) of the online help entry for every <b>backup</b> command.</p>
<p>To list every backup command whose name or short description includes a specified keyword, use the <b>backup apropos</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-topic</b> &lt;<i>help string</i>&gt;+</dt> 
<dd>Indicates each command for which to display the complete online help entry. Omit the <b>backup</b> part of the command name, providing only the operation code (for example, specify <b>dump</b>, not <b>backup dump</b>). If this argument is omitted, the output briefly describes every <b>backup</b> command.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The online help entry for each backup command consists of the following two or three lines:</p>
<ul> <li>The first line names the command and briefly describes its function.</li> <li>The second line lists aliases for the command, if any.</li> <li>The final line, which begins with the string &quot;Usage&quot;, lists the command's options in the prescribed order. Online help entries use the same symbols (for example, brackets) as the reference pages in this document.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following example displays the online help entry for the <b>backup</b> <b>dump</b> command:</p>

<pre>   % backup help dump
   backup dump: start dump
   Usage: backup dump -volumeset &lt;volume set name&gt; -dump &lt;dump level name&gt;
   [-portoffset &lt;TC port offset&gt;]  [-at &lt;Date/time to start dump&gt;+]
   [-append]  [-n]  [-file &lt;load file&gt;]  [-help]
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_apropos</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
