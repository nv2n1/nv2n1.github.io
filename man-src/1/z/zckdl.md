---
title: "zckdl(1)"
name: "zckdl"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zckdl/"
description: "zckdl – download a zchunk file"
---

<p><code>zckdl</code> – download a zchunk file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zckdl</code></td> <td>[<code>--fail-no-ranges</code>] [<code>-q</code> | <code>--quiet</code>] [<code>-s</code> <var>file</var> | <code>--source</code>=<var>file</var>] [<code>-v</code> | <code>--verbose</code>] <var>url</var></td> </tr>
</table><table> <tr> <td><code>zckdl</code></td> <td><code>-</code>? | <code>--help</code> | <code>--usage</code> | <code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>zckdl</code> utility attempts to download a zchunk file in an optimized way, taking into consideration the chunked structure.</p>
<p>The <code>zckdl</code> utility accepts the following optional arguments:</p>
<dl> 
<dt><code>--fail-no-ranges</code></dt> 
<dd>If the server does not support ranges, fail instead of downloading the whole file.</dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>Quiet operation; only display warning and error messages. If specified twice, only display error messages.</dd> 
<dt><code>-s</code> | <code>--source</code></dt> 
<dd>Specify the file to use as a source with the premise that most of the chunks in the downloaded file will be the same.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose operation; display some diagnostic output.</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Display program usage information and exit.</dd> 
<dt><code>--usage</code></dt> 
<dd>Display brief program usage information and exit.</dd> 
<dt><code>--version</code></dt> 
<dd>Display program version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>zckdl</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Download a zchunk file that is hopefully not much different from the previous version:</p>

<p><code>zckdl -s doc1.txt.zck https://example.com/doc2.txt.zck</code></p> <h2>SEE ALSO</h2>
<p>unzck(1), zck(1), zck_delta_size(1), zck_gen_zdict(1), zck_read_header(1)</p> <h2>AUTHOR</h2>
<p>The <code>zckdl</code> utility was written by Jonathan Dieter ⟨jdieter@gmail.com⟩. This manual page stub was written by Peter Pentchev ⟨roam@ringlet.net⟩.</p>
