---
title: "ugrep-indexer(1)"
name: "ugrep-indexer"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ugrep-indexer/"
description: "ugrep-indexer – file indexer to accelerate recursive searching"
---

<p><b>ugrep-indexer</b> -- file indexer to accelerate recursive searching</p> <h2>SYNOPSIS</h2>
<pre><code>ugrep-indexer [-0...9] [-c|-d|-f] [-I] [-q] [-S] [-s] [-X] [-z] [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ugrep-indexer</b> utility recursively indexes files to accelerate recursive searching with the <b>ug --index</b> <i>PATTERN</i> commands:</p>
<dl> 
 
<dd>$ <b>ugrep-indexer</b> [<b>-I</b>] [<b>-z</b>]</dd> 
 
<dd>...</dd> 
 
<dd>$ <b>ug</b> <b>--index</b> [<b>-I</b>] [<b>-z</b>] [<b>-r</b>|<b>-R</b>] <i>OPTIONS</i> <i>PATTERN</i></dd> 
 
<dd>$ <b>ugrep</b> <b>--index</b> [<b>-I</b>] [<b>-z</b>] [<b>-r</b>|<b>-R</b>] <i>OPTIONS</i> <i>PATTERN</i></dd>
</dl>
<p>where option <b>-I</b> or <b>--ignore-binary</b> ignores binary files, which is recommended to limit indexing storage overhead and to reduce search time. Option <b>-z</b> or <b>--decompress</b> indexes and searches archives and compressed files.</p>
<p>Indexing speeds up searching file systems that are large and cold (not recently cached in RAM) and file systems that are generally slow to search. Note that indexing may not speed up searching few files or recursively searching fast file systems.</p>
<p>Searching with <b>ug --index</b> is safe and never skips modified files that may match after indexing; the <b>ug --index</b> <i>PATTERN</i> command always searches files and directories that were added or modified after indexing. When option <b>--stats</b> is used with <b>ug --index</b>, a search report is produced showing the number of files skipped not matching any indexes and the number of files and directories that were added or modified after indexing. Note that searching with <b>ug --index</b> may significantly increase the start-up time when complex regex patterns are specified that contain large Unicode character classes combined with `*' or `+' repeats, which should be avoided.</p>
<p><b>ugrep-indexer</b> stores a hidden index file in each directory indexed. The size of an index file depends on the number of files indexed and the specified indexing accuracy. Higher accuracy produces larger index files to improve search performance by reducing false positives (a false positive is a match prediction for a file when the file does not match the regex pattern.)</p>
<p><b>ugrep-indexer</b> accepts an optional <i>PATH</i> to the root of the directory tree to index. The default is to index the working directory tree.</p>
<p><b>ugrep-indexer</b> incrementally updates indexes. To force reindexing, specify option <b>-f</b> or <b>--force</b>. Indexes are deleted with option <b>-d</b> or <b>--delete</b>.</p>
<p><b>ugrep-indexer</b> may be stopped and restarted to continue indexing at any time. Incomplete index files do not cause errors.</p>
<p>ASCII, UTF-8, UTF-16 and UTF-32 files are indexed and searched as text files unless their UTF encoding is invalid. Files with other encodings are indexed as binary files and can be searched with non-Unicode regex patterns using <b>ug --index </b><b>-U</b>.</p>
<p>When <b>ugrep-indexer</b> option <b>-I</b> or <b>--ignore-binary</b> is specified, binary files are ignored and not indexed. Avoid searching these non-indexed binary files with <b>ug --index -I</b> using option <b>-I</b>.</p>
<p><b>ugrep-indexer</b> option <b>-X</b> or <b>--ignore-files</b> respects gitignore rules. Likewise, avoid searching non-indexed ignored files with <b>ug --index</b> <b>--ignore-files</b> using option <b>--ignore-files</b>.</p>
<p>Archives and compressed files are indexed with <b>ugrep-indexer</b> option <b>-z</b> or <b>--decompress</b>. Otherwise, archives and compressed files are indexed as binary files or are ignored with option <b>-I</b> or <b>--ignore-binary</b>. Note that once an archive or compressed file is indexed as a binary file, it will not be reindexed with option <b>-z</b> to index the contents of the archive or compressed file. Only files that are modified after indexing are reindexed, which is determined by comparing time stamps.</p>
<p>Symlinked files are indexed with <b>ugrep-indexer</b> option <b>-S</b> or <b>--dereference-files</b>. Symlinks to directories are never followed.</p>
<p>To save a log file of the indexing process, specify option <b>-v</b> or <b>--verbose</b> and redirect standard output to a log file. All messages and warnings are sent to standard output and captured by the log file.</p>
<p>A .ugrep-indexer configuration file with configuration options is loaded when present in the working directory or in the home directory. A configuration option consists of the name of a long option and its argument when applicable.</p>
<p>The following options are available:</p>
<dl> 
<dt><b>-0</b>, <b>-1</b>, <b>-2</b>, <b>-3</b>, ..., <b>-9</b>, <b>--accuracy</b>=<i>DIGIT</i></dt> 
<dd>Specifies indexing accuracy. A low accuracy reduces the indexing storage overhead at the cost of a higher rate of false positive pattern matches (more noise). A high accuracy reduces the rate of false positive regex pattern matches (less noise) at the cost of an increased indexing storage overhead. An accuracy between 2 and 7 is recommended. The default accuracy is 4.</dd> 
<dt><b>-.</b>, <b>--hidden</b></dt> 
<dd>Index hidden files and directories.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Recursively check and report indexes without reindexing files.</dd> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>Recursively remove index files.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force reindexing of files, even those that are already indexed.</dd> 
<dt><b>-I</b>, <b>--ignore-binary</b></dt> 
<dd>Do not index binary files.</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>Quiet mode: do not display indexing statistics.</dd> 
<dt><b>-S</b>, <b>--dereference-files</b></dt> 
<dd>Follow symbolic links to files. Symbolic links to directories are never followed.</dd> 
<dt><b>-s</b>, <b>--no-messages</b></dt> 
<dd>Silent mode: nonexistent and unreadable files are ignored, i.e. their error messages and warnings are suppressed.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Produce verbose output. Files are marked A for archive, C for compressed, and B for binary or I for ignored binary. Deletions are marked D.</dd> 
<dt><b>-X</b>, <b>--ignore-files</b>, <b>--ignore-files</b>=<i>FILE</i></dt> 
<dd>Do not index files and directories matching the globs in FILE encountered during indexing. The default FILE is `.gitignore'. This option may be repeated to specify additional files.</dd> 
<dt><b>-z</b>, <b>--decompress</b></dt> 
<dd>Index the contents of compressed files and archives. Hidden files in archives are ignored unless option <b>-.</b> or <b>--hidden</b> is specified. Option <b>-I</b> or <b>--ignore-binary</b> ignores compressed binary files. When used with option <b>--zmax</b>=<i>NUM</i>, indexes the contents of compressed files and archives stored within archives up to NUM levels deep. Supported compression formats: gzip (.gz), compress (.Z), zip, 7z, bzip2 (requires suffix .bz, .bz2, .bzip2, .tbz, .tbz2, .tb2, .tz2), lzma and xz (requires suffix .lzma, .tlz, .xz, .txz), lz4 (requires suffix .lz4), zstd (requires suffix .zst, .zstd, .tzst), brotli (requires suffix .br), bzip3 (requires suffix .bz3).</dd> 
<dt><b>--zmax</b>=<i>NUM</i></dt> 
<dd>When used with option <b>-z</b> (<b>--decompress</b>), indexes the contents of compressed files and archives stored within archives by up to NUM expansion levels deep. The default <b>--zmax</b>=1 only permits indexing uncompressed files stored in cpio, pax, tar, zip and 7z archives; compressed files and archives are detected as binary files and are effectively ignored. Specify <b>--zmax</b>=2 to index compressed files and archives stored in cpio, pax, tar, zip and 7z archives. NUM may range from 1 to 99 for up to 99 decompression and de-archiving steps. Increasing NUM values gradually degrades performance.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>ugrep-indexer</b> utility exits with one of the following values:</p>
<dl> 
<dt>0</dt> 
<dd>Indexes are up to date.</dd> 
<dt>1</dt> 
<dd>Indexing check <b>-c</b> detected missing and outdated index files.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Recursively and incrementally index all non-binary files showing progress:</p>
<dl> 
 
<dd>$ ugrep-indexer -I -v</dd>
</dl>
<p>Recursively and incrementally index all non-binary files, including non-binary files stored in archives and in compressed files, showing progress:</p>
<dl> 
 
<dd>$ ugrep-indexer -z -I -v</dd>
</dl>
<p>Incrementally index all non-binary files, including archives and compressed files, show progress, follow symbolic links to files (but not to directories), but do not index files and directories matching the globs in .gitignore:</p>
<dl> 
 
<dd>$ ugrep-indexer -z -I -v -S -X</dd>
</dl>
<p>Force re-indexing of all non-binary files, including archives and compressed files, follow symbolic links to files (but not to directories), but do not index files and directories matching the globs in .gitignore:</p>
<dl> 
 
<dd>$ ugrep-indexer -f -z -I -v -S -X</dd>
</dl>
<p>Same, but decrease index file storage to a minimum by decreasing indexing accuracy from 4 (the default) to 0:</p>
<dl> 
 
<dd>$ ugrep-indexer -f -0 -z -I -v -S -X</dd>
</dl>
<p>Increase search performance by increasing the indexing accuracy from 4 (the default) to 7 at a cost of larger index files:</p>
<dl> 
 
<dd>$ ugrep-indexer -f7zIvSX</dd>
</dl>
<p>Recursively delete all hidden ._UG#_Store index files to restore the directory tree to non-indexed:</p>
<dl> 
 
<dd>$ ugrep-indexer -d</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2021-2025 Robert A. van Engelen &lt;engelen@acm.org&gt;</p>
<p><b>ugrep-indexer</b> is released under the BSD-3 license. All parts of the software have reasonable copyright terms permitting free redistribution. This includes the ability to reuse all or parts of the ugrep source tree.</p> <h2>SEE ALSO</h2>
<p>ug(1), ugrep(1).</p> <h2>BUGS</h2>
<p>Report bugs at:</p>
<dl> 
 
<dd>https://github.com/Genivia/ugrep-indexer/issues</dd>
</dl>
