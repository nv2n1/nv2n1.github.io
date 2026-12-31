---

title: "djvuextract(1)"
name: "djvuextract"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djvuextract/"
description: "djvuextract – Extract chunks from DjVu image files."
---

<p>djvuextract – Extract chunks from DjVu image files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>djvuextract [-page=pagenum] djvufile [chkid=filename]...</code></pre><h2>DESCRIPTION</h2>
<p>Program <b>djvuextract</b> extracts raw chunk data from a DjVu file <i>djvufile</i>. These chunks can then be re-assembled into DjVu files using program <b>djvumake</b>.</p>
<p>Option <b>-page</b> can be used to specify a particular page. Otherwise the first page of the document is assumed. Each remaining argument specifies that the raw data associated with all the chunks named <i>chkid</i> will be concatenated into the file named <i>filename</i>. Chunks named <b>BG44</b> and <b>FG44</b> are handled slightly differently: the program generates legal <small>IW44</small> files instead of simply saving the raw data.</p>
<p>See the man page <b><a href="/docs/linux/man/1-djvumake/">djvumake</a></b>(1) for related information.</p>
 <h2>CREDITS</h2>
<p>This program was written by Léon Bottou &lt;leonb@users.sourceforge.net&gt; and was then improved by Andrei Erofeev &lt;andrew_erofeev@yahoo.com&gt;, Bill Riemers &lt;docbill@sourceforge.net&gt; and many others.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djvumake/">djvumake</a></b>(1)</p>
