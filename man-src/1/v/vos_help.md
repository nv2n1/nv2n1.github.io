---
title: "vos_help(1)"
name: "vos_help"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_help/"
description: "vos_help – Displays help for vos commands"
---

<p>vos_help – Displays help for vos commands</p> <h2>SYNOPSIS</h2>
<p>vos help [-topic &lt;help string&gt;+] [-help]</p><p>vos h [-t &lt;help string&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos help</b> command displays the complete online help entry (short description and syntax statement) for each command operation code specified by the <b>-topic</b> argument. If the <b>-topic</b> argument is omitted, the output includes the first line (name and short description) of the online help entry for every <b>vos</b> command.</p>
<p>To list every <b>vos</b> command whose name or short description includes a specified keyword, use the <b>vos apropos</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-topic</b> &lt;<i>help string</i>&gt;+</dt> 
<dd>Identifies each command for which to display the complete online help entry. Omit the <b>vos</b> part of the command name, providing only the operation code (for example, specify <b>create</b>, not <b>vos create</b>). If this argument is omitted, the output briefly describes every <b>vos</b> command.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The online help entry for each <b>vos</b> command consists of the following two or three lines:</p>
<ul> <li>The first line names the command and briefly describes its function.</li> <li>The second line lists aliases for the command, if any.</li> <li>The final line, which begins with the string &quot;Usage&quot;, lists the command's options in the prescribed order. Online help entries use the same symbols (for example, brackets) as the reference pages in this document.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following command displays the online help entry for the <b>vos create</b> command:</p>

<pre>   % vos help create
   vos create: create a new volume
   Usage: vos create -server &lt;machine name&gt; -partition &lt;partition name&gt;
   -name &lt;volume name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth]
   [-verbose] [-help]
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_apropos</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
