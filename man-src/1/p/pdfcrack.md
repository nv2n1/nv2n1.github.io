---

title: "pdfcrack(1)"
name: "pdfcrack"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfcrack/"
description: "pdfcrack – Password recovery tool for PDF-files"
---

<p> pdfcrack &#8211; Password recovery tool for PDF-files</p>
<h2>SYNOPSIS</h2>
<p> <code>pdfcrack </code> [ <code>-f</code> ] FILE [<i>OPTION</i>]&#8230;</p>
<h2>DESCRIPTION</h2>
<p> <code>PDFCrack </code> is a tool for recovering passwords and content from PDF-files. </p>
<p> If aborted with Ctrl-C or by receiving a SIGINT signal, <code>pdfcrack</code> will automatically save current position. The position will be saved in a file called <code>savedstate.sav</code> in current working directory. </p>
<p> Mandatory arguments for long options are mandatory for short options too.</p>
<h2>OPTIONS</h2>
<dl>
<dt>
&nbsp;<code>-b</code>,&nbsp;<code>--bench</code></dt>
<dd> perform benchmark and exit</dd>
<dt>
&nbsp;<code>-c</code>,&nbsp;<code>--charset=</code><i>STRING</i></dt>
<dd> Use the characters in <i>STRING</i> as charset</dd>
<dt><code>-w</code>, <code>--wordlist=</code><i>FILE</i></dt>
<dd> Use <i>FILE</i> as source of passwords to try</dd>
<dt><code>-n</code>, <code>--minpw=</code><i>INTEGER</i></dt>
<dd> Skip trying passwords shorter than <i>INTEGER</dd>
<dt></i><code>-m</code>, <code>--maxpw=</code><i>INTEGER</i></dt>
<dd> Stop when reaching this <i>INTEGER</i> passwordlength</dd>
<dt><code>-l</code>, <code>--loadstate=</code><i>FILE</i></dt>
<dd>
&nbsp;Continue from the state saved in&nbsp;<i>FILE</dd>
<dt>
&nbsp;</i><code>-o</code>,&nbsp;<code>--owner</code></dt>
<dd> Work with the ownerpassword</dd>
<dt>
&nbsp;<code>-u</code>,&nbsp;<code>--user</code></dt>
<dd> Work with the userpassword (default)</dd>
<dt>
&nbsp;<code>-p</code>,&nbsp;<code>--password=</code><i>STRING</i></dt>
<dd> Give userpassword to speed up breaking ownerpassword (implies <code>-o</code>)</dd>
<dt>
&nbsp;<code>-q</code>,&nbsp;<code>--quiet</code></dt>
<dd> Run quietly</dd>
<dt><code>-s</code>, <code>--permutate</code></dt>
<dd> Try permutating the passwords (currently only supports switching first character to uppercase)</dd>
<dt>
&nbsp;<code>-v</code>,&nbsp;<code>--version</code></dt>
<dd> Print version and exit</dd></dl>
<h2>REPORTING BUGS</h2>
<p> Via e-mail to Henning Noren &lt;confusion42 [at] users.sourceforge.net&gt; or report on project page at <a rel="nofollow" href="http://pdfcrack.sourceforge.net/">http://pdfcrack.sourceforge.net/</a></p>
<h2>AUTHOR</h2>
<p> Henning Noren</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2009 Henning Noren &lt;confusion42 [at] users.sourceforge.net&gt;<br/>
 This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;<a rel="nofollow" href="http://www.gnu.org/licenses/gpl.html">http://www.gnu.org/licenses/gpl.html</a>&gt;. There is NO WARRANTY, to the extent permitted by law. </p>
