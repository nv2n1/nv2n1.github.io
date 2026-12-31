---

title: "pdfcrack(1)"
name: "pdfcrack"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfcrack/"
description: "pdfcrack – Password recovery tool for PDF-files"
---

<p>pdfcrack – Password recovery tool for PDF-files</p> <h2>SYNOPSIS</h2>
<pre><code>pdfcrack [ -f ] FILE [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>PDFCrack</b> is a tool for recovering passwords and content from PDF-files.</p>
<p>If aborted with Ctrl-C or by receiving a SIGINT signal, <b>pdfcrack</b> will automatically save current position. The position will be saved in a file called <b>savedstate.sav</b> in current working directory.</p>
<p>Mandatory arguments for long options are mandatory for short options too.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--bench</b></dt> 
<dd>perform benchmark and exit</dd> 
<dt><b>-c</b>, <b>--charset=</b><i>STRING</i></dt> 
<dd>Use the characters in <i>STRING</i> as charset</dd> 
<dt><b>-w</b>, <b>--wordlist=</b><i>FILE</i></dt> 
<dd>Use <i>FILE</i> as source of passwords to try</dd> 
<dt><b>-n</b>, <b>--minpw=</b><i>INTEGER</i></dt> 
<dd>Skip trying passwords shorter than <i>INTEGER</i></dd> 
<dt><b>-m</b>, <b>--maxpw=</b><i>INTEGER</i></dt> 
<dd>Stop when reaching this <i>INTEGER</i> passwordlength</dd> 
<dt><b>-l</b>, <b>--loadstate=</b><i>FILE</i></dt> 
<dd>Continue from the state saved in <i>FILE</i></dd> 
<dt><b>-o</b>, <b>--owner</b></dt> 
<dd>Work with the ownerpassword</dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>Work with the userpassword (default)</dd> 
<dt><b>-p</b>, <b>--password=</b><i>STRING</i></dt> 
<dd>Give userpassword to speed up breaking ownerpassword (implies <b>-o</b>)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Run quietly</dd> 
<dt><b>-s</b>, <b>--permutate</b></dt> 
<dd>Try permutating the passwords (currently only supports switching first character to uppercase)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Via e-mail to Henning Noren &lt;confusion42@users.sourceforge.net&gt; or report on project page at http://pdfcrack.sourceforge.net/</p> <h2>AUTHOR</h2>
<p>Henning Noren</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 Henning Noren &lt;confusion42@users.sourceforge.net&gt; <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
