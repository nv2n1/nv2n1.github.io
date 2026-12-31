---

title: "lou_translate(1)"
name: "lou_translate"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lou_translate/"
description: "lou_translate – A Braille translator for large scale testing of liblouis Braille translation tables"
---

<p>lou_translate – A Braille translator for large scale testing of liblouis Braille translation tables</p> <h2>SYNOPSIS</h2>
<pre><code>lou_translate [OPTIONS] TABLE</code></pre><h2>DESCRIPTION</h2>
<p>Translate whatever is on standard input and print it on standard output. It is intended for large-scale testing of the accuracy of braille translation and back-translation.</p> <h3>TABLE is either:</h3>
<dl> 
<dt>- a query</dt> 
<dd>KEY[:VALUE] [KEY[:VALUE] ...]</dd> 
<dt>- a file list</dt> 
<dd>FILE[,FILE,...]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>-f</b>, <b>--forward</b></dt> 
<dd>forward translation using the given table</dd> 
<dt><b>-b</b>, <b>--backward</b></dt> 
<dd>backward translation using the given table If neither <b>-f</b> nor <b>-b</b> are specified forward translation is assumed</dd> 
<dt><b>-d</b>, <b>--display-table</b></dt> 
<dd>use the given display table for the translation. The display table determines how braille dot patterns are encoded as text (decoded in case of backward translation). Without a display table, the braille encoding is determined by the translation table, when it is specified as a file list, or Unicode braille when the table is specified as a query. For clarity and reliability, it is recommended to always make the display table explicit.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>lou_translate language:en grade:2 region:en-US &lt; input.txt</dd> 
 
<dd>Do a forward translation of English text to grade 2 contracted braille according to the U.S. braille standard.</dd> 
 
<dd>lou_translate -d en-us-brf.dis language:en grade:2 region:en-US &lt; input.txt</dd> 
 
<dd>Here we do the same forward translation but with a specific ASCII braille encoding instead of Unicode braille.</dd> 
 
<dd>lou_translate -d unicode.dis en-us-g2.ctb &lt; input.txt</dd> 
 
<dd>Do a forward translation with table en-us-g2.ctb and Unicode braille encoding.</dd> 
 
<dd>echo &quot;,! qk br{n fox&quot; | lou_translate -b -d text_nabcc.dis language:en grade:2 region:en-US</dd> 
 
<dd>Do a backward translation with the English grade 2 table. Note that the ASCII braille input (as shown here) must match the specified display table (North American Braille Computer Code in this case).</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by John J. Boyer.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to liblouis-liblouisxml@freelists.org. <br/> Liblouis home page: &lt;http://www.liblouis.io&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 ViewPlus Technologies, Inc. and JJB Software, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>lou_translate</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lou_translate</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info liblouis</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
