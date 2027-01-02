---
title: "fs_help(1)"
name: "fs_help"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_help/"
description: "fs_help – Displays help for fs commands"
---

<p>fs_help – Displays help for fs commands</p> <h2>SYNOPSIS</h2>
<p>fs help [-topic &lt;help string&gt;+] [-help]</p><p>fs h [-t &lt;help string&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs help</b> command displays the complete online help entry (short description and syntax statement) for each command operation code specified by the <b>-topic</b> argument. If the <b>-topic</b> argument is omitted, the output includes the first line (name and short description) of the online help entry for every <b>fs</b> command.</p>
<p>To display every <b>fs</b> command whose name or short description includes a specified keyword, use the <b>fs apropos</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-topic</b> &lt;<i>help string</i>&gt;+</dt> 
<dd>Indicates each command for which to display the complete online help entry. Omit the <b>fs</b> part of the command name, providing only the operation code (for example, specify &quot;setacl&quot;, not &quot;fs setacl&quot;). If this argument is omitted, the output briefly describes every <b>fs</b> command.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The online help entry for each fs command consists of the following two or three lines:</p>
<ul> <li>The first line names the command and briefly describes its function.</li> <li>The second line lists aliases for the command, if any.</li> <li>The final line, which begins with the string &quot;Usage&quot;, lists the command's options in the prescribed order. Online help entries use the same symbols (for example, brackets) as the reference pages in this document.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following command displays the online help entry for the <b>fs setacl</b> command:</p>

<pre>   % fs help setacl
   fs setacl: set access control list
   aliases: sa
   Usage: fs setacl -dir &lt;directory&gt;+
   -acl &lt;access list entries&gt;+ [-clear] [-negative] [-help]
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs</b>(1), <b>fs_apropos</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
