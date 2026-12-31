---

title: "pdfatfi(1)"
name: "pdfatfi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfatfi/"
description: "pdfatfi – Help program for the LaTeX package attachfile2."
---

<p>pdfatfi – Help program for the LaTeX package attachfile2.</p> <h2>SYNOPSIS</h2>
<pre><code>pdfatfi &lt;command&gt; [&lt;options&gt;] &lt;file[.atfi]&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Helper program for the LaTeX package attachfile2.</p>
<p>This package also tries to get and add meta information data, such as file size, file date, checksum, ....</p>
<p>The script pdfatfi.pl is provided for use with old versions of pdfTeX and XeTeX that do not provide access to file metadata.</p>
<p>The use of the Perl script is not mandatory. This data can be shown by PDF viewers, but they are not a requirement of the PDF specification.</p>
<p>Package attachfile2 and the Perl script communicate via an auxiliary file with file extension .atfi. The script is used between two LaTeX runs and updates the auxiliary file.</p>

<pre>latex test
pdfatfi test
latex test
dvips test
ps2pdf test.ps test.pdf</pre>
 <h2>OPTIONS</h2>
<p>Various options are supported</p>
<dl> 
<dt>--help</dt> 
<dd>Show help text.</dd> 
<dt>--version</dt> 
<dd>Print version number</dd> 
<dt>--(no)quiet</dt> 
<dd>Suppress/don't suppress messages</dd> 
<dt>--(no)verbose</dt> 
<dd>Verbose (not verbose) printing.</dd> 
<dt>--(no)debug</dt> 
<dd>Debug infomation printed (not printed)</dd>
</dl> <h2>BUGS</h2>
<p>Please log issues on the GitHub homepage: <br/> https://github.com/ho-tex/attachfile2/issues.</p> <h2>AUTHOR</h2>
<p>Heiko Oberdiek (ho-tex@tug.org)</p> <h2>SEE ALSO</h2>
<p>See attachfile2.pdf for more details.</p>
