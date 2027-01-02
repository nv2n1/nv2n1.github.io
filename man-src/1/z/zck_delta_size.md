---
title: "zck_delta_size(1)"
name: "zck_delta_size"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zck_delta_size/"
description: "zck_delta_size – calculate the differences between two zchunk files"
---

<p><code>zck_delta_size</code> – calculate the differences between two zchunk files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zck_delta_size</code></td> <td>[<code>-v</code> | <code>--verbose</code>] <var>file1</var> <var>file2</var></td> </tr>
</table><table> <tr> <td><code>zck_delta_size</code></td> <td><code>-</code>? | <code>--help</code> | <code>--usage</code> | <code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>zck_delta_size</code> utility examines two zchunk compressed files and determines how similar they are: how many chunks are the same between the files, so that tools like e.g. <a href="/docs/linux/man/1-rsync/">rsync</a>(1) or zckdl(1) could only transfer the small parts that differ instead of the full files. This is especially useful for structured files that have been compressed using the zck(1) tool's <code>-s</code> (<code>--split</code>) option.</p>
<p>The <code>zck_delta_size</code> utility accepts the following optional arguments:</p>
<dl> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose operation; display some diagnostic output.</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Display program usage information and exit.</dd> 
<dt><code>--usage</code></dt> 
<dd>Display brief program usage information and exit.</dd> 
<dt><code>--version</code></dt> 
<dd>Display program version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>zck_delta_size</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Examine two zchunk files:</p>

<p><code>zck_delta_size doc1.txt.zck doc2.txt.zck</code></p> <h2>SEE ALSO</h2>
<p>unzck(1), zck(1), zck_gen_zdict(1), zck_read_header(1), zckdl(1)</p> <h2>AUTHOR</h2>
<p>The <code>zck_delta_size</code> utility was written by Jonathan Dieter ⟨jdieter@gmail.com⟩. This manual page stub was written by Peter Pentchev ⟨roam@ringlet.net⟩.</p>
