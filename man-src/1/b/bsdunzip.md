---
title: "bsdunzip(1)"
name: "bsdunzip"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsdunzip/"
description: "bsdunzip – extract files from a ZIP archive"
---

<p><code>bsdunzip</code> – extract files from a ZIP archive</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bsdunzip</code></td> <td>[<code>-aCcfjLlnopqtuvy</code>] [{ <code>-O</code> | <code>-I</code> } <var>encoding</var>] [<code>-d</code> <var>dir</var>] [<code>-x</code> <var>pattern</var>] [<code>-P</code> <var>password</var>] <var>zipfile</var> [<var>member ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The following options are available:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>When extracting a text file, convert DOS-style line endings to Unix-style line endings.</dd> 
<dt><code>-C</code></dt> 
<dd>Match file names case-insensitively.</dd> 
<dt><code>-c</code></dt> 
<dd>Extract to stdout/screen. When extracting files from the zipfile, they are written to stdout. This is similar to <code>-p</code>, but does not suppress normal output.</dd> 
<dt><code>-d</code> <var>dir</var></dt> 
<dd>Extract files into the specified directory rather than the current directory.</dd> 
<dt><code>-f</code></dt> 
<dd>Update existing. Extract only files from the zipfile if a file with the same name already exists on disk and is older than the former. Otherwise, the file is silently skipped.</dd> 
<dt><code>-I</code> <var>encoding</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-O</code> <var>encoding</var></dt> 
<dd>Convert filenames from the specified encoding.</dd> 
<dt><code>-j</code></dt> 
<dd>Ignore directories stored in the zipfile; instead, extract all files directly into the extraction directory.</dd> 
<dt><code>-L</code></dt> 
<dd>Convert the names of the extracted files and directories to lowercase.</dd> 
<dt><code>-l</code></dt> 
<dd>List, rather than extract, the contents of the zipfile.</dd> 
<dt><code>-n</code></dt> 
<dd>No overwrite. When extracting a file from the zipfile, if a file with the same name already exists on disk, the file is silently skipped.</dd> 
<dt><code>-o</code></dt> 
<dd>Overwrite. When extracting a file from the zipfile, if a file with the same name already exists on disk, the existing file is replaced with the file from the zipfile.</dd> 
<dt><code>-p</code></dt> 
<dd>Extract to stdout. When extracting files from the zipfile, they are written to stdout. The normal output is suppressed as if <code>-q</code> was specified.</dd> 
<dt><code>-P</code> <var>password</var></dt> 
<dd>Extract encrypted files using a password. Putting a password on the command line using this option can be insecure.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet: print less information while extracting.</dd> 
<dt><code>-t</code></dt> 
<dd>Test: do not extract anything, but verify the checksum of every file in the archive.</dd> 
<dt><code>-u</code></dt> 
<dd>Update. When extracting a file from the zipfile, if a file with the same name already exists on disk, the existing file is replaced with the file from the zipfile if and only if the latter is newer than the former. Otherwise, the file is silently skipped.</dd> 
<dt><code>-v</code></dt> 
<dd>List verbosely, rather than extract, the contents of the zipfile. This differs from <code>-l</code> by using the long listing. Note that most of the data is currently fake and does not reflect the content of the archive.</dd> 
<dt><code>-x</code> <var>pattern</var></dt> 
<dd>Exclude files matching the pattern <var>pattern</var>.</dd> 
<dt><code>-y</code></dt> 
<dd>Print four digit years in listings instead of two.</dd> 
<dt><code>-Z</code> <var>mode</var></dt> 
<dd>Emulate zipinfo(1L) mode. Enabling zipinfo(1L) mode changes the way in which additional arguments are parsed. Currently only zipinfo(1L) mode 1 is supported, which lists the file names one per line.</dd> 
<dt><var>[member ...]</var></dt> 
<dd>Optional list of members to extract from the zipfile. Can include patterns, e.g., <var>'memberdir/*'</var> will extract all files and dirs below memberdir.</dd>
</dl>
<p>Note that only one of <code>-n</code>, <code>-o</code>, and <code>-u</code> may be specified. If specified filename is &quot;-&quot;, then data is read from <var>stdin</var>.</p> <h2>ENVIRONMENT</h2>
<p>If the <code>UNZIP_DEBUG</code> environment variable is defined, the <code>-q</code> command-line option has no effect, and additional debugging information will be printed to <var>stderr</var>.</p> <h2>COMPATIBILITY</h2>
<p>The <code>bsdunzip</code> utility aims to be sufficiently compatible with other implementations to serve as a drop-in replacement in the context of the ports(7) system. No attempt has been made to replicate functionality which is not required for that purpose.</p>
<p>For compatibility reasons, command-line options will be recognized if they are listed not only before but also after the name of the zipfile.</p>
<p>Normally, the <code>-a</code> option should only affect files which are marked as text files in the zipfile's central directory. Since the archive(3) library does not provide access to that information, it is not available to the <code>bsdunzip</code> utility. Instead, the <code>bsdunzip</code> utility will assume that a file is a text file if no non-ASCII characters are present within the first block of data decompressed for that file. If non-ASCII characters appear in subsequent blocks of data, a warning will be issued.</p>
<p>The <code>bsdunzip</code> utility is only able to process ZIP archives handled by <a href="/docs/linux/man/3-libarchive/">libarchive</a>(3). Depending on the installed version of <a href="/docs/linux/man/3-libarchive/">libarchive</a>(3), this may or may not include self-extracting or ZIPX archives.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libarchive/">libarchive</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>bsdunzip</code> utility appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>bsdunzip</code> utility and this manual page were written by Dag-Erling Smørgrav &lt;<a href="mailto:des@FreeBSD.org">des@FreeBSD.org</a>&gt;. It uses the archive(3) library developed by <br/> Tim Kientzle &lt;<a href="mailto:kientzle@FreeBSD.org">kientzle@FreeBSD.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>The <code>bsdunzip</code> utility performs two scans of the command-line for arguments before and after the archive name, so as to maintain compatibility with Info-ZIP unzip. As a result, the POSIX ‘<code>--</code>’ double-dash string used to separate options from arguments will need to be repeated. For example, to extract a &quot;-a.jpg&quot; from &quot;-b.zip&quot; with overwrite, one would need to invoke</p>
<p><code>bsdunzip -o -- -a.jpg -- -b.zip</code></p>
