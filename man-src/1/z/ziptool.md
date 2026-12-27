---
title: "ziptool(1)"
name: "ziptool"
section: "1"
letter: "z"
url: "/docs/linux/man/1-ziptool/"
description: "ziptool – modify zip archives"
---

<p><code>ziptool</code> – modify zip archives</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ziptool</code></td> <td>[<code>-ceghnrst</code>] [<code>-l</code> <var>length</var>] [<code>-o</code> <var>offset</var>] <var>zip-archive</var> <code>command</code> [<var>command-args ...</var>] [<code>command</code> [<var>command-args ...</var>] ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ziptool</code> modifies the zip archive <var>zip-archive</var> according to the <var>commands</var> given.</p>
<p>Supported options:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>Check zip archive consistency when opening it.</dd> 
<dt><code>-e</code></dt> 
<dd>Error if archive already exists (only useful with <code>-n</code>).</dd> 
<dt><code>-g</code></dt> 
<dd>Guess file name encoding (for <code>stat</code> command).</dd> 
<dt><code>-h</code></dt> 
<dd>Display help.</dd> 
<dt><code>-l</code> <var>length</var></dt> 
<dd>Only read <var>length</var> bytes of archive. See also <code>-o</code>.</dd> 
<dt><code>-n</code></dt> 
<dd>Create archive if it doesn't exist. See also <code>-e</code>.</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>Start reading input archive from <var>offset</var>. See also <code>-l</code>.</dd> 
<dt><code>-r</code></dt> 
<dd>Print raw file name encoding without translation (for <code>stat</code> command).</dd> 
<dt><code>-s</code></dt> 
<dd>Follow file name convention strictly (for <code>stat</code> command).</dd> 
<dt><code>-t</code></dt> 
<dd>Disregard current file contents, if any. <i>Note</i>: use this with care, it deletes all existing file contents when you modify the archive.</dd>
</dl> <h3>Commands</h3>
<p>For all commands below, the index is zero-based. In other words, the first entry in the zip archive has index 0.</p>
<p>Supported commands and arguments are:</p>
<dl> 
<dt><code>add</code> <var>name content</var></dt> 
<dd>Add file called <var>name</var> using the string <var>content</var> from the command line as data.</dd> 
<dt><code>add_dir</code> <var>name</var></dt> 
<dd>Add directory <var>name</var>.</dd> 
<dt><code>add_file</code> <var>name file_to_add offset len</var></dt> 
<dd>Add file <var>name</var> to archive, using <var>len</var> bytes from the file <var>file_to_add</var> as input data, starting at <var>offset</var>.</dd> 
<dt><code>add_from_zip</code> <var>name archivename index offset len</var></dt> 
<dd>Add file called <var>name</var> to archive using data from another zip archive <var>archivename</var> using the entry with index <var>index</var> and reading <var>len</var> bytes from <var>offset</var>.</dd> 
<dt><code>cat</code> <var>index</var></dt> 
<dd>Output file contents for entry <var>index</var> to stdout.</dd> 
<dt><code>count_extra</code> <var>index flags</var></dt> 
<dd>Print the number of extra fields for archive entry <var>index</var> using <var>flags</var>.</dd> 
<dt><code>count_extra_by_id</code> <var>index extra_id flags</var></dt> 
<dd>Print number of extra fields of type <var>extra_id</var> for archive entry <var>index</var> using <var>flags</var>.</dd> 
<dt><code>delete</code> <var>index</var></dt> 
<dd>Remove entry at <var>index</var> from zip archive.</dd> 
<dt><code>delete_extra</code> <var>index extra_idx flags</var></dt> 
<dd>Remove extra field number <var>extra_idx</var> from archive entry <var>index</var> using <var>flags</var>.</dd> 
<dt><code>delete_extra_by_id</code> <var>index extra_id extra_index flags</var></dt> 
<dd>Remove extra field number <var>extra_index</var> of type <var>extra_id</var> from archive entry <var>index</var> using <var>flags</var>.</dd> 
<dt><code>get_archive_comment</code></dt> 
<dd>Print archive comment.</dd> 
<dt><code>get_archive_flag</code> <var>flag</var></dt> 
<dd>Print state of archive flag <var>flag</var>.</dd> 
<dt><code>get_extra</code> <var>index extra_index flags</var></dt> 
<dd>Print extra field <var>extra_index</var> for archive entry <var>index</var> using <var>flags</var>.</dd> 
<dt><code>get_extra_by_id</code> <var>index extra_id extra_index flags</var></dt> 
<dd>Print extra field <var>extra_index</var> of type <var>extra_id</var> for archive entry <var>index</var> using <var>flags</var>.</dd> 
<dt><code>get_file_comment</code> <var>index</var></dt> 
<dd>Get file comment for archive entry <var>index</var>.</dd> 
<dt><code>get_num_entries</code> <var>flags</var></dt> 
<dd>Print number of entries in archive using <var>flags</var>.</dd> 
<dt><code>name_locate</code> <var>name flags</var></dt> 
<dd>Find entry in archive with the filename <var>name</var> using <var>flags</var> and print its index.</dd> 
<dt><code>rename</code> <var>index name</var></dt> 
<dd>Rename archive entry <var>index</var> to <var>name</var>.</dd> 
<dt><code>replace_file_contents</code> <var>index data</var></dt> 
<dd>Replace file contents for archive entry <var>index</var> with the string <var>data</var>.</dd> 
<dt><code>set_archive_comment</code> <var>comment</var></dt> 
<dd>Set archive comment to <var>comment</var>.</dd> 
<dt><code>get_archive_flag</code> <var>flag</var> <var>value</var></dt> 
<dd>Set archive flag <var>flag</var> to <var>value</var>.</dd> 
<dt><code>set_extra</code> <var>index extra_id extra_index flags value</var></dt> 
<dd>Set extra field number <var>extra_index</var> of type <var>extra_id</var> for archive entry <var>index</var> using <var>flags</var> to <var>value</var>.</dd> 
<dt><code>set_file_comment</code> <var>index comment</var></dt> 
<dd>Set file comment for archive entry <var>index</var> to string <var>comment</var>.</dd> 
<dt><code>set_file_compression</code> <var>index method compression_flags</var></dt> 
<dd>Set file compression method for archive entry <var>index</var> to <var>method</var> using <var>compression_flags</var>. <i>Note</i>: Currently, <var>compression_flags</var> are ignored.</dd> 
<dt><code>set_file_encryption</code> <var>index method password</var></dt> 
<dd>Set file encryption method for archive entry <var>index</var> to <var>method</var> with password <var>password</var>.</dd> 
<dt><code>set_file_mtime</code> <var>index timestamp</var></dt> 
<dd>Set file modification time for archive entry <var>index</var> to UNIX mtime <var>timestamp</var>.</dd> 
<dt><code>set_file_mtime_all</code> <var>timestamp</var></dt> 
<dd>Set file modification time for all archive entries to UNIX mtime <var>timestamp</var>.</dd> 
<dt><code>set_password</code> <var>password</var></dt> 
<dd>Set default password for encryption/decryption to <var>password</var>.</dd> 
<dt><code>stat</code> <var>index</var></dt> 
<dd>Print information about archive entry <var>index</var>.</dd>
</dl> <h3>Flags</h3>
<p>Some commands take flag arguments. Each character in the argument sets the corresponding flag. Use 0 or the empty string for no flags.</p>
<p>Supported flags are:</p> <dl> 
<dt><var>4</var></dt> 
<dd><code>ZIP_FL_ENC_CP437</code></dd> 
<dt><var>8</var></dt> 
<dd><code>ZIP_FL_ENC_UTF_8</code></dd> 
<dt><var>C</var></dt> 
<dd><code>ZIP_FL_NOCASE</code></dd> 
<dt><var>c</var></dt> 
<dd><code>ZIP_FL_CENTRAL</code></dd> 
<dt><var>d</var></dt> 
<dd><code>ZIP_FL_NODIR</code></dd> 
<dt><var>l</var></dt> 
<dd><code>ZIP_FL_LOCAL</code></dd> 
<dt><var>r</var></dt> 
<dd><code>ZIP_FL_ENC_RAW</code></dd> 
<dt><var>s</var></dt> 
<dd><code>ZIP_FL_ENC_STRICT</code></dd> 
<dt><var>u</var></dt> 
<dd><code>ZIP_FL_UNCHANGED</code></dd>
</dl> <h3>Archive flags</h3>
<p><code>get_archive_flag</code> and <code>set_archive_flag</code> work on the following flags:</p>
<ul> <li><code>create-or-keep-empty-file-for-archive</code></li> <li><code>is-torrentzip</code></li> <li><code>rdonly</code></li> <li><code>want-torrentzip</code></li>
</ul> <h3>Compression Methods</h3>
<p>Some commands take compression method arguments. Supported methods are:</p>
<ul> <li><code>default</code></li> <li><code>deflate</code></li> <li><code>store</code></li>
</ul> <h3>Encryption Methods</h3>
<p>Some commands take encryption method arguments. Supported methods are:</p>
<ul> <li><code>none</code></li> <li><code>AES-128</code></li> <li><code>AES-192</code></li> <li><code>AES-256</code></li>
</ul> <h2>EXIT STATUS</h2>
<p>The <code>ziptool</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Add a file called teststring.txt to the zip archive testbuffer.zip with data “This is a test.\n” where “\n” is replaced with a newline character:</p> <pre>ziptool testbuffer.zip add teststring.txt \&quot;This is a test.\n\&quot;</pre> <p>Delete the first file from the zip archive testfile.zip:</p> <pre>ziptool testfile.zip delete 0</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-zipcmp/">zipcmp</a>(1), <a href="/docs/linux/man/1-zipmerge/">zipmerge</a>(1), libzip(3)</p> <h2>HISTORY</h2>
<p><code>ziptool</code> was added in libzip 1.1.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
