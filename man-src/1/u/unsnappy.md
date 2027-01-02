---
title: "unsnappy(1)"
name: "unsnappy"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unsnappy/"
description: "snappy, unsnappy – Snappy compression and decompression with and without framing"
---

<p><code>snappy</code>, <code>unsnappy</code> – Snappy compression and decompression with and without framing</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>snappy</code></td> <td>[<code>-f</code>] [<var>file</var>] <code>&gt;</code> snappy.sn|.sz</td> </tr>
</table><table> <tr> <td><code>snappy</code></td> <td><code>-d</code> [<code>-i</code>] [<var>file</var>]</td> </tr>
</table><table> <tr> <td><code>unsnappy</code></td> <td>[<code>-i</code>] [<var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Without <code>-d</code>, compresses <var>file</var> (standard input stream if &quot;<b>-</b>&quot;, the default) with Snappy to the standard output stream, then assesses the compression ratio achieved to the standard error stream. <br/> With <code>-f</code>, the Snappy framing format is produced.</p>
<p>When run as <code>unsnappy</code>, or with <code>-d</code>, decompresses <var>file</var> (likewise) from Snappy, or the Snappy framing format (detected automatically), to the standard output stream. <br/> With <code>-i</code>, decompression and framing errors are ignored and processing continues.</p>
<p>As a format limitation, if <var>file</var> isn't seekable when producing or decompressing unframed Snappy streams, it will be read into memory in its entirety.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>1</b></dt> 
<dd>If a decompression error (invalid or truncated Snappy block) or a framing error (Stream identifier (<b>0xFF</b>) frame invalid, unknown reserved unskippable chunk ([<b>0x02</b>, <b>0x7F</b>]) frame encountered, checksum mismatch).</dd> 
<dt><b>2</b></dt> 
<dd>On an I/O error.</dd> 
<dt><b>3</b></dt> 
<dd>When compressing without <code>-f</code> and <var>file</var> is larger than 4GiB. (Output unaffected, but see BUGS.)</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>After compressing,</p>
<p><code>data: 2048576 -&gt; 1099105 (53.65%)</code></p><p>means that the <var>file</var> data was <code>2048576</code> bytes, which were compressed down to <code>1099105</code> bytes, and the output is thus <code>53.65%</code> the size.</p><h2>SEE ALSO</h2>
<p><a href="https://google.github.io/snappy/">The Snappy homepage</a></p> <h2>CONFORMING TO</h2>
<p>The framed format, with MIME type ‘<code>application/x-snappy-framed</code>’, version 2013-10-25: <a href="https://github.com/google/snappy/blob/main/framing_format.txt">Snappy framing format description</a>.</p>
<p>The unframed format, as described in <a href="https://github.com/google/snappy/blob/main/format_description.txt">Snappy compressed format description</a>, as provided by the upstream library “libsnappy”.</p> <h2>BUGS</h2>
<p>The largest representable unframed stream is of size 4GiB-1B (= 4·1024·1024·1024B-1B = 4294967295B). Above this size the length stored in the header becomes mangled, so the stream may be semantically correct but will produce an incorrect (short) output when decompressing. <code>snappy</code> warns about this and exits <b>3</b>.</p>
<p>On 32-bit systems it is impossible to produce unframed streams from files larger than 4GiB-1B at all due to an API limitation (EXIT STATUS <b>2</b>). On 32-bit systems the output size and compression ratio will be misrepresented if compression produces an unframed output larger than 4GiB-1B. It is also impossible to decompress such files there.</p>
<p>Supposedly, compressors which produce checksums with inverted byte order exist in the wild.</p>
