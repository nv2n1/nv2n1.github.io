---
title: "zck(1)"
name: "zck"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zck/"
description: "zck – compress a file using the zchunk format"
---

<p><code>zck</code> – compress a file using the zchunk format</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zck</code></td> <td>[<code>-D</code> <var>file</var> | <code>--dict</code>=<var>file</var>] [<code>-m</code> <var>chunk</var> | <code>--manual</code>=<var>chunk</var>] [<code>-o</code> <var>file</var> | <code>--output</code>=<var>file</var>] [<code>-s</code> <var>string</var> | <code>--split</code>=<var>string</var>] [<code>-v</code> | <code>--verbose</code>] <var>file</var></td> </tr>
</table><table> <tr> <td><code>zck</code></td> <td><code>-</code>? | <code>--help</code> | <code>--usage</code> | <code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>zck</code> utility creates a new zchunk file from the data in the specified input file.</p>
<p><i>NOTE:</i> If no output file is specified using the <code>-o</code> option, the <code>zck</code> utility will place the new file with the .zck extension in the <i>current</i> working directory, not in the directory where the original file resides.</p>
<p>The <code>zck</code> utility accepts the following optional arguments:</p>
<dl> 
<dt><code>-D</code>, <code>--dict</code></dt> 
<dd>Set the zstd compression dictionary to the specified file.</dd> 
<dt><code>-m</code>, <code>--manual</code></dt> 
<dd>Do not do any automatic chunking (implies <code>-s</code>).</dd> 
<dt><code>-o</code>, <code>--output</code></dt> 
<dd>Output to the specified file.</dd> 
<dt><code>-s</code>, <code>--split</code></dt> 
<dd>Split chunks at the beginning of the specified string.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose operation; display some diagnostic output.</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Display program usage information and exit.</dd> 
<dt><code>--usage</code></dt> 
<dd>Display brief program usage information and exit.</dd> 
<dt><code>--version</code></dt> 
<dd>Display program version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>zck</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Create (in the current directory) a zchunk-compressed words.zck file from a dictionary:</p>

<p><code>zck /usr/share/dict/words</code></p>
<p>The same, but specify an output file:</p>

<p><code>zck -o /tmp/words.txt.zck /usr/share/dict/words</code></p>
<p>Generate a zchunk file with chunks separated on HTML sections:</p>

<p><code>zck -s '&lt;h2&gt;' doc.html</code></p> <h2>SEE ALSO</h2>
<p>unzck(1), zck_delta_size(1), zck_gen_zdict(1), zck_read_header(1), zckdl(1)</p> <h2>AUTHOR</h2>
<p>The <code>zck</code> utility was written by Jonathan Dieter ⟨jdieter@gmail.com⟩. This manual page stub was written by Peter Pentchev ⟨roam@ringlet.net⟩.</p>
