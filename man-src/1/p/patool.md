---
title: "patool(1)"
name: "patool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-patool/"
description: "patool – portable archive file manager for the command line"
---

<p>patool – portable archive file manager for the command line</p> <h2>SYNOPSIS</h2>
<pre><code>patool [global-options] (list|test|extract|create|diff|search|repack|formats|version) [command-options] [command-arguments]...</code></pre><h2>DESCRIPTION</h2>
<p>Various archive formats can be created, extracted, tested, listed, searched, repacked and compared by <b>patool</b>. The advantage of patool is its simplicity in handling archive files without having to remember a myriad of programs and options.</p>
<p>The archive format is determined by the <a href="/docs/linux/man/1-file/">file</a>(1) program and as a fallback by the archive file extension.</p>
<p><b>patool</b> supports 7z (.7z, .cb7), ACE (.ace, .cba), ADF (.adf), ALZIP (.alz), APE (.ape), AR (.a), ARC (.arc), ARJ (.arj), BZIP2 (.bz2), BZIP3 (.bz3), CAB (.cab), CHM (.chm), COMPRESS (.Z), CPIO (.cpio), DEB (.deb), DMS (.dms), FLAC (.flac), FREEARC (.arc), GZIP (.gz), ISO (.iso), LRZIP (.lrz), LZH (.lha, .lzh), LZIP (.lz), LZMA (.lzma), LZOP (.lzo), RPM (.rpm), RAR (.rar, .cbr), RZIP (.rz), SHN (.shn), TAR (.tar, .cbt), UDF (.udf), XZ (.xz), ZIP (.zip, .jar, .cbz), ZOO (.zoo), ZPAQ (.zpaq) and ZSTANDARD (.zst) archive formats. <br/> It relies on helper applications to handle those archive formats (for example <b>xz</b> for XZ (.xz) archives).</p>
<p>The archive formats BZIP2, GZIP, TAR, XZ and ZIP are supported natively and do not require helper applications to be installed. When using Python &gt;= 3.14 the ZSTANDARD archive format is also supported natively.</p>
 <h2>EXAMPLES</h2><p> <b>patool extract archive.zip otherarchive.rar</b> <br/> <b>patool --verbose test dist.tar.gz</b> <br/> <b>patool list package.deb</b> <br/> <b>patool --verbose create myfiles.zip file1.txt dir/</b> <br/> <b>patool diff release1.0.tar.xz release2.0.zip</b> <br/> <b>patool search &quot;def urlopen&quot; python-3.3.tar.gz</b> <br/> <b>patool repack linux-2.6.33.tar.gz linux-2.6.33.tar.bz2</b></p> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more info about what patool does, and display the output of helper applications. Can be given multiple times to increase the output even more.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Work quietly, except the commands <b>formats</b> and <b>version</b> still print their output. Conflicts with <b>--verbose</b>. If given twice suppresses error output from archive commands.</dd> 
<dt><b>--non-interactive</b></dt> 
<dd>Try to prevent any interactive user input (i.e. prompting for passwords or for overwriting duplicate files). Use this option with care since overwriting files or ignoring password prompts could lead to unintended consequences. <br/> This only works for archive programs that allow preventing user prompts. Currently those are <b>arj</b>, <b>7z</b> and <b>rar</b>.</dd>
</dl> <h2>COMMANDS</h2>
<p>The following rules apply to all commands:</p>
<ul> <li>Existing files are never overwritten.</li> <li>The original archive will never be removed.</li> <li>Files outside the output directory will never be created. This relies on archive program options to prevent unpacking of files with an absolute path name (e.g. <b>--no-absolute-filenames</b> for <b><a href="/docs/linux/man/1-cpio/">cpio</a>(1)</b>).</li>
</ul>
<p>The following commands are available.</p> <h3>extract</h3>
<p><b>patool</b> <b>extract</b> [<b>--outdir</b> <i>directory</i>] [<b>--password</b> <i>password</i>] &lt;<i>archive</i>&gt;...</p>
<p>Extract files from given archives. The original archives will never be removed and are left as is.</p>
<dl> 
<dt><b>--outdir</b> <i>directory</i></dt> 
<dd>Extract to the given output directory. Default is to extract to the current working directory.</dd> 
<dt><b>--password</b> <i>password</i></dt> 
<dd>Use given password for password-protected archives.</dd>
</dl>
<p>If the archive contains exactly one file or directory, the archive contents are extracted directly to the output directory. Else the files are extracted in a newly created subdirectory of the output directory. The new directory is named after the archive filename without the extension. <br/> This prevents cluttering the output directory with a lot of files from the extracted archive.</p>
<p>All extracted files are ensured that they are readable by the current user.</p>
<p>If extracting an archive has an error in the middle of operation, patool does not remove the temporary extraction directory This directory whose name starts with <b>Unpack_</b> has all files that have been extracted before the error.</p> <h3>list</h3>
<p><b>patool</b> <b>list</b> [<b>--password</b> <i>password</i>] &lt;<i>archive</i>&gt;...</p>
<dl> 
<dt><b>--password</b> <i>password</i></dt> 
<dd>Use given password for password-protected archives.</dd>
</dl>
<p>List files in archives.</p> <h3>create</h3>
<p><b>patool</b> <b>create</b> [<b>--password</b> <i>password</i>] &lt;<i>archive</i>&gt; &lt;<i>file-or-directory</i>&gt;...</p>
<dl> 
<dt><b>--password</b> <i>password</i></dt> 
<dd>Use given password for password-protected archives.</dd>
</dl>
<p>Create an archive from given files. All of the given files to add to the archive must be readable by the current user. The format of the archive to create is determined by the archive file extension. If the archive program has options to maximize file compression, <b>patool</b> uses those options.</p> <h3>test</h3>
<p><b>patool</b> <b>test</b> [<b>--password</b> <i>password</i>] &lt;<i>archive</i>&gt;...</p>
<dl> 
<dt><b>--password</b> <i>password</i></dt> 
<dd>Use given password for password-protected archives.</dd>
</dl>
<p>Test the given archives. If the helper application does not support testing, the archive contents are listed instead.</p> <h3>diff</h3>
<p><b>patool</b> <b>diff</b> &lt;<i>archive1</i>&gt; &lt;<i>archive2</i>&gt;</p>
<p>Show differences between two archives with the <b><a href="/docs/linux/man/1-diff/">diff</a>(1)</b> program. The diff options used are <b>-urN</b>.</p> <h3>search</h3>
<p><b>patool</b> <b>search</b> [<b>--password</b> <i>password</i>] &lt;<i>pattern</i>&gt; &lt;<i>archive</i>&gt;</p>
<dl> 
<dt><b>--password</b> <i>password</i></dt> 
<dd>Use given password for password-protected archives.</dd>
</dl>
<p>Unpack the given archive in a temporary directory and search in archive contents for given pattern using the <b><a href="/docs/linux/man/1-grep/">grep</a>(1)</b> program. The grep options used are <b>-r</b>; additional options can be supplied with the <b>GREP_OPTIONS</b> environment variable.</p> <h3>repack</h3>
<p><b>patool</b> <b>repack</b> &lt;<i>archive</i>&gt; &lt;<i>archive_new</i>&gt;</p>
<p>Extract and re-compress archive to a different format. The target archive format is determined by the file extension of <i>archive_new</i>.</p> <h3>formats</h3>
<p><b>patool</b> <b>formats</b></p>
<p>Show all supported archive formats (i.e. which helper applications are available).</p> <h3>version</h3>
<p><b>patool</b> <b>version</b></p>
<p>Print version information.</p> <h2>HELP OPTION</h2>
<p>Specifying the help option <b>-h</b> or <b>--help</b> displays help for patool itself, or a command. <br/> For example: <br/> <b>patool -h</b> - display help for patool <br/> <b>patool extract --help</b> - display help for the extract command</p> <h2>AUTHOR</h2>
<p>Bastian Kleineidam &lt;bastian.kleineidam@web.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2026 Bastian Kleineidam</p>
