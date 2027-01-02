---
title: "unzck(1)"
name: "unzck"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unzck/"
description: "unzck – decompress a file in the zchunk format"
---

<p><code>unzck</code> – decompress a file in the zchunk format</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>unzck</code></td> <td>[<code>-c</code> | <code>--stdout</code>] [<code>--dict</code>] [<code>-v</code> | <code>--verbose</code>] <var>file</var></td> </tr>
</table><table> <tr> <td><code>unzck</code></td> <td><code>-</code>? | <code>--help</code></td> </tr>
</table><table> <tr> <td><code>unzck</code></td> <td><code>--usage</code></td> </tr>
</table><table> <tr> <td><code>unzck</code></td> <td><code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>unzck</code> utility extracts the original file from a zchunk-compressed one.</p>
<p><i>NOTE:</i> The <code>unzck</code> utility will place the new file without the .zck extension in the <i>current</i> working directory, not in the directory where the original file resides.</p>
<p>The <code>unzck</code> utility accepts the following optional arguments:</p>
<dl> 
<dt><code>-c</code>, <code>--stdout</code></dt> 
<dd>Extract the data to the standard output stream, do not write it to a file.</dd> 
<dt><code>--dict</code></dt> 
<dd>Only extract the zstd compression dictionary.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose operation; display some diagnostic output.</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Display program usage information and exit.</dd> 
<dt><code>--usage</code></dt> 
<dd>Display brief program usage information and exit.</dd> 
<dt><code>--version</code></dt> 
<dd>Display program version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>unzck</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Create (in the current directory) an uncompressed words file from a compressed one:</p>

<p><code>unzck /mnt/xfer/words.zck</code></p>
<p>Do not create the words file, but send the contents to the standard output stream:</p>

<p><code>unzck -c /mnt/xfer/words.zck</code></p> <h2>SEE ALSO</h2>
<p>zck(1), zck_delta_size(1), zck_gen_zdict(1), zck_read_header(1), zckdl(1)</p> <h2>AUTHOR</h2>
<p>The <code>unzck</code> utility was written by Jonathan Dieter ⟨jdieter@gmail.com⟩. This manual page stub was written by Peter Pentchev ⟨roam@ringlet.net⟩.</p>
