---
title: "yaz-iconv(1)"
name: "yaz-iconv"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaz-iconv/"
description: "yaz-iconv – YAZ Character set conversion utility"
---

<p>yaz-iconv – YAZ Character set conversion utility</p> <h2>SYNOPSIS</h2>
<pre><code>yaz-iconv [-f from] [-t to] [-v] [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>yaz-iconv</b> converts data in the character set specified by <i>from</i> to output in the character set as specified by <i>to</i>.</p>
<p>This <b>yaz-iconv</b> utility is similar to the <b>iconv</b> found on many POSIX systems (Glibc, Solaris, etc).</p>
<p>If no <i>file</i> is specified, <b>yaz-iconv</b> reads from standard input.</p> <h2>OPTIONS</h2>
<p>-f<i>from</i>]</p>
<p>Specify the character set <i>from</i> of the input file. Should be used in conjunction with option -t.</p>
<p>-t<i>to</i>]</p>
<p>Specify the character set <i>of</i> of the output. Should be used in conjunction with option -f.</p>
<p>-v</p>
<p>Print more information about the conversion process.</p> <h2>ENCODINGS</h2>
<p>The yaz-iconv command and the API as defined in yaz/yaz-iconv.h is a wrapper for the library system call iconv. But YAZ' iconv utility also implements conversions on its own. The table below lists characters sets (or encodings) that are supported by YAZ. Each character set is marked with either <i>encode</i> or <i>decode</i>. If an encoding is encode-enabled, YAZ may convert <i>to</i> the designated encoding. If an encoding is decode-enabled, YAZ may convert <i>from</i> the designated encoding.</p>
<p>marc8 (encode, decode)</p>
<p>The <b>MARC8</b>[1] encoding as defined by the Library of Congress. Most MARC21/USMARC records use this encoding.</p>
<p>marc8s (encode, decode)</p>
<p>Like MARC8 but conversion prefers non-combined characters in the Latin-1 plane over combined characters.</p>
<p>marc8lossy (encode)</p>
<p>Lossy encoding of MARC-8.</p>
<p>marc8lossless (encode)</p>
<p>Lossless encoding of MARC8.</p>
<p>utf8 (encode, decode)</p>
<p>The most commonly used UNICODE encoding on the Internet.</p>
<p>iso8859-1 (encode, decode)</p>
<p>ISO-8859-1, AKA Latin-1.</p>
<p>iso5426 (decode)</p>
<p>ISO 5426. Some MARC records (UNIMARC) use this encoding.</p>
<p>iso5428:1984 (encode, decode)</p>
<p>ISO 5428:1984.</p>
<p>advancegreek (encode, decode)</p>
<p>An encoding for Greek in use by some vendors (Advance).</p>
<p>danmarc (decode)</p>
<p><b>Danmarc (in danish)</b>[2] is an encoding based on UNICODE which is used for DanMARC2 records.</p> <h2>EXAMPLES</h2>
<p>The following command converts from ISO-8859-1 (Latin-1) to UTF-8.</p>
 <pre>    yaz-iconv -f ISO-8859-1 -t UTF-8 &lt;input.lst &gt;output.lst
   </pre>  <h2>FILES</h2>
<p><i>prefix</i>/bin/yaz-iconv</p>
<p><i>prefix</i>/include/yaz/yaz-iconv.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-yaz/">yaz</a>(7) <a href="/docs/linux/man/1-iconv/">iconv</a>(1)</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>MARC8</dd>
</dl>
<p>https://loc.gov/marc/specifications/speccharmarc8.html</p>
<dl> 
<dt> 2.</dt> 
<dd>Danmarc (in danish)</dd>
</dl>
<p>https://www.kat-format.dk/danMARC2/Danmarc2.4.htm</p>
