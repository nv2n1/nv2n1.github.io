---
title: "zck_gen_zdict(1)"
name: "zck_gen_zdict"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zck_gen_zdict/"
description: "zck_gen_zdict – extract a dictionary and optionally the separate chunks from a zdict file"
---

<p><code>zck_gen_zdict</code> – extract a dictionary and optionally the separate chunks from a zdict file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zck_gen_zdict</code></td> <td>[<code>-d</code> <var>directory</var> | <code>--dir</code>=<var>directory</var>] [<code>-v</code> | <code>--verbose</code>] <var>file</var></td> </tr>
</table><table> <tr> <td><code>zck_gen_zdict</code></td> <td><code>-</code>? | <code>--help</code> | <code>--usage</code> | <code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>zck_gen_zdict</code> utility reads the specified zchunk file, extracts the dictionary used during the compression, and optionally uncompresses the individual chunks into the specified directory.</p>
<p>The <code>zck_gen_zdict</code> utility accepts the following optional arguments:</p>
<dl> 
<dt><code>-d</code>, <code>--dir</code></dt> 
<dd>In addition to extracting the dictionary, uncompress the individual chunks as sequential files into the specified directory.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose operation; display some diagnostic output.</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Display program usage information and exit.</dd> 
<dt><code>--usage</code></dt> 
<dd>Display brief program usage information and exit.</dd> 
<dt><code>--version</code></dt> 
<dd>Display program version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>zck_gen_zdict</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Extract a zchunk file's dictionary into the words.txt.zdict file:</p>

<p><code>zck_gen_zdict words.txt.zck</code></p>
<p>Extract the dictionary into words.txt.zdict and also the chunks into the chunks/ directory:</p>

<p><code>zck_gen_zdict -d chunks/ words.txt.zck</code></p> <h2>SEE ALSO</h2>
<p>unzck(1), zck(1), zck_delta_size(1), zck_read_header(1), zckdl(1)</p> <h2>AUTHOR</h2>
<p>The <code>zck_gen_zdict</code> utility was written by Jonathan Dieter ⟨jdieter@gmail.com⟩. This manual page stub was written by Peter Pentchev ⟨roam@ringlet.net⟩.</p>
