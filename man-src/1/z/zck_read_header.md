---
title: "zck_read_header(1)"
name: "zck_read_header"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zck_read_header/"
description: "zck_read_header – display information from the header of a zchunk file"
---

<p><code>zck_read_header</code> – display information from the header of a zchunk file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zck_read_header</code></td> <td>[<code>-c</code> | <code>--show-chunks</code>] [<code>-f</code> | <code>--verify</code>] [<code>-q</code> | <code>--quiet</code>] [<code>-v</code> | <code>--verbose</code>] <var>file</var></td> </tr>
</table><table> <tr> <td><code>zck_read_header</code></td> <td><code>-</code>? | <code>--help</code> | <code>--usage</code> | <code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>zck_read_header</code> utility reads a zchunk file's header and displays some of the information recorded there.</p>
<p>The <code>zck_read_header</code> utility accepts the following optional arguments:</p>
<dl> 
<dt><code>-c</code>, <code>--show-chunks</code></dt> 
<dd>Display information about the individual chunks, too.</dd> 
<dt><code>-f</code>, <code>--verify</code></dt> 
<dd>Instead of only reading the zchunk file's header, read the whole file and verify its integrity.</dd> 
<dt><code>-q</code>, <code>--quiet</code></dt> 
<dd>Quiet operation; only display error messages.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose operation; display some diagnostic output.</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Display program usage information and exit.</dd> 
<dt><code>--usage</code></dt> 
<dd>Display brief program usage information and exit.</dd> 
<dt><code>--version</code></dt> 
<dd>Display program version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>zck_read_header</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Examine a zchunk file's header:</p>

<p><code>zck_delta_size doc.txt.zck</code></p> <h2>SEE ALSO</h2>
<p>unzck(1), zck(1), zck_delta_size(1), zck_gen_zdict(1), zckdl(1)</p> <h2>AUTHOR</h2>
<p>The <code>zck_read_header</code> utility was written by Jonathan Dieter ⟨jdieter@gmail.com⟩. This manual page stub was written by Peter Pentchev ⟨roam@ringlet.net⟩.</p>
