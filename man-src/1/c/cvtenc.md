---

title: "cvtenc(1)"
name: "cvtenc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvtenc/"
description: "cvtenc – file encoding converter"
---

<p>cvtenc – file encoding converter</p>
 <h2>SYNOPSIS</h2>
<pre><code>cvtenc [-Encoding encoding] [-EscapeIn yes|NO] [-EscapeOut yes|NO]
filename</code></pre><h2>DESCRIPTION</h2>
<p>Converts a file encoded in a specified or default non-unicode encoding to unicode (UTF16), or, if the file is already in unicode, converts it to a specified or default non-unicode encoding. The converted text is printed to standard out. If the filename is a hyphen then this tool reads from standard input.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-Encoding</b> <i> encoding</i></dt> 
<dd>Specify non-unicode encoding to be used. The direction of conversion depends on whether the file given as input is recognized as unicode (from the higher order bytes). To get a list of available encodings, enter &quot;list&quot; for the encoding. If this is not specified, the default encoding for the current locale is used.</dd> 
<dt><b>-EscapeIn</b> <i>YES|NO</i></dt> 
<dd>Specify '-EscapeIn YES' (the default is 'NO') to parse the input for \u escape sequences (as in property lists).</dd> 
<dt><b>-EscapeOut</b> <i>YES|NO</i></dt> 
<dd>Specify '-EscapeOut YES' (the default is 'NO') to generate \u escape sequences (as in property lists) in the output. Note, this might produce unexpected results for some encodings.</dd> 
<dt><b>-Unicode</b> <i>IN|OUT</i></dt> 
<dd>Specify '-Unicode IN' (or '-Unicode OUT') to control the direction of conversion rather than having the tool guess it on the basis of the content it reads. Using '-Unicode IN' means that the tool reads UTF16 data and writes C-String data, while using '-Unicode OUT' merans that the tool reads C-String data and writes UTF16 data.   </dd>
</dl> <h2>HISTORY</h2>
<p>Written in 2002. Minr update in 2010.</p><p>This manual page first appeared in gnustep-base 1.9.2 (March 2004).</p> <h2>AUTHORS</h2>
<p><b>cvtenc</b> was written by Richard Frith-Macdonald &lt;rfm@gnu.org&gt;</p>
