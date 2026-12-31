---

title: "g3cat(1)"
name: "g3cat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g3cat/"
description: "g3cat – concatenate multiple g3 documents"
---

<p>g3cat – concatenate multiple g3 documents</p> <h2>SYNOPSIS</h2>
<pre><code>g3cat [-l] [-a] g3-file1 ...</code></pre><h2>DESCRIPTION</h2>
<p><i>g3cat </i> concatenates g3 files. These can either be 'raw', that is, bitmaps packed according to the CCITT T.4 standard for one-dimensional bitmap encoding, or 'digifax' files, created by GNU's GhostScript package with the <b>digifax </b> drivers. Its output is a concatenation of all the input files, in raw G3 format, with two white lines in between.</p>
<p>If a - is given as input file, stdin is used.</p>
<p>If the input data is malformed, a warning is printed to stderr, and the output file will have a blank line at this place.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l </b></dt> 
<dd>separate files with a one-pixel wide black line.</dd> 
<dt><b>-h &lt;blank lines&gt;</b></dt> 
<dd>specifies the number of blank lines <i>g3cat</i> should prepend to each page. Default is 0.</dd> 
<dt><b>-L &lt;lines&gt;</b></dt> 
<dd>limit lenght of output page to maximum &lt;lines&gt; lines.</dd>
</dl> <h2>SPECIAL-CASE OPTIONS</h2>
<dl> 
<dt><b>-w &lt;width&gt;</b></dt> 
<dd>specifies the desired page width in pixels per line. Default is 1728 PELs, and this is mandatory if you want to send the fax to a standard fax machine. If one of the input files doesn't match this line width (for example because it was created by a broken G3 creator), a warning is printed, and the line width is transparently fixed.</dd> 
<dt><b>-a </b></dt> 
<dd>byte-align the end-of-line codes (EOL) in the file. Every EOL will end at a byte boundary, that is, with a  01 byte.</dd> 
<dt><b>-p &lt;pad&gt;</b></dt> 
<dd>specifies a minimum number of bytes that each output line must be padded to. Padding is done with 0-bits before the EOL code.</dd> 
<dt><b>-R</b></dt> 
<dd>suppress output of end-of-page code (RTC).  </dd>
</dl> <h2>Example</h2>
<p>The following example will put a header line on a given g3 page, 'page1' and put the result into 'page2':</p>
<p>echo '$header' | pbmtext | pbm2g3 | g3cat - page1 &gt;page2</p>
 <h2>FILES</h2>
<p>-- <br/>
</p>
 <h2>BUGS</h2>
<p>Hopefully none :-).</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-g32pbm/">g32pbm</a>(1), <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8), <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1)</p>
 <h2>AUTHORS</h2>
<p><i>g3cat</i> is Copyright (C) 1993 by Gert Doering, &lt;gert@greenie.muc.de&gt;</p>
