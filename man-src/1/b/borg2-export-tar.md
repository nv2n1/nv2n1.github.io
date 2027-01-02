---
title: "borg2-export-tar(1)"
name: "borg2-export-tar"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-export-tar/"
description: "borg-export-tar – Export archive contents as a tarball"
---

<p>borg-export-tar - Export archive contents as a tarball</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] export-tar [options] NAME FILE [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a tarball from an archive.</p>
<p>When giving '-' as the output FILE, Borg will write a tar stream to standard output.</p>
<p>By default (<b>--tar-filter=auto</b>) Borg will detect whether the FILE should be compressed based on its file extension and pipe the tarball through an appropriate filter before writing it to FILE:</p> <ul> <li>.tar.gz or .tgz: gzip</li> <li>.tar.bz2 or .tbz: bzip2</li> <li>.tar.xz or .txz: xz</li> <li>.tar.zstd, .tar.zst or .tzst: zstd (in-process, level 3)</li> <li>.tar.lz4: lz4</li>
</ul><p>For zstd, Borg compresses in-process using libzstd instead of piping through an external program (set BORG_ZSTD_MT_WORKERS to use multiple compression threads). The other formats are piped through the respective external filter program.</p>
<p>Alternatively, a <b>--tar-filter</b> program may be explicitly specified. It should read the uncompressed tar stream from stdin and write a compressed/filtered tar stream to stdout.</p>
<p>Depending on the <b>--tar-format</b> option, these formats are created:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--tar-format</td> <td style="border-right-style: solid;">Specification</td> <td>Metadata</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BORG</td> <td style="border-right-style: solid;">BORG specific, like PAX</td> <td>all as supported by borg</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">PAX</td> <td style="border-right-style: solid;">POSIX.1-2001 (pax) format</td> <td>GNU + atime/ctime/mtime ns + xattrs</td> </tr> <tr> <td style="border-right-style: solid;">GNU</td> <td style="border-right-style: solid;">GNU tar format</td> <td>mtime s, no atime/ctime, no ACLs/xattrs/bsdflags</td> </tr>
</table>
<p>With <b>--sparse</b>, files whose content contains runs of all-zero chunks are written as sparse tar members (GNU sparse format 1.0, as GNU tar creates it in POSIX mode), storing only a hole map and the non-zero data. This requires <b>--tar-format BORG</b> or <b>PAX</b>. Such tarballs can be much smaller for sparse files (e.g. disk images) and extract to sparse files again with GNU tar's or bsdtar's sparse support (as well as with <b>borg import-tar</b> / <b>borg extract --sparse</b>). Notes: hole detection works at the granularity of borg's content chunks (it does not depend on the original file having been a sparse file - but some short or unaligned zero runs may be stored literally); sparse-unaware tar implementations will extract a member as <b>GNUSparseFile.0/&lt;name&gt;</b> containing the raw hole map and data (the same caveat applies to tarballs created by GNU tar); for members needing &gt;= 8 GiB of stored (non-hole) data, the stored size is base-256 encoded in the tar header (the GNU/star encoding of big numbers, understood by GNU tar, libarchive/bsdtar and python) - logical file sizes are unlimited anyway.</p>
<p>By default the entire archive is extracted but a subset of files and directories can be selected by passing a list of <b>PATHs</b> as arguments. The file selection can further be restricted by using the <b>--exclude</b> option.</p>
<p>For more help on include/exclude patterns, see the <i>borg_patterns</i> command output.</p>
<p><b>--progress</b> can be slower than no progress display, since it makes one additional pass over the archive metadata.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>NAME</b></dt> 
<dd>specify the archive name</dd> 
<dt><b>FILE</b></dt> 
<dd>output tar file. &quot;-&quot; to write to stdout instead.</dd> 
<dt><b>PATH</b></dt> 
<dd>paths to extract; patterns are supported</dd>
</dl><h3>options</h3> <dl> 
<dt><b>--tar-filter</b></dt> 
<dd>filter program to pipe data through</dd> 
<dt><b>--list</b></dt> 
<dd>output verbose list of items (files, dirs, ...)</dd> 
<dt><b>--tar-format</b><i> FMT</i></dt> 
<dd>select tar format: BORG, PAX or GNU</dd> 
<dt><b>--sparse</b></dt> 
<dd>write sparse tar members (GNU sparse format 1.0) for files containing all-zero chunks (BORG and PAX formats only)</dd>
</dl><h3>Include/Exclude options</h3> <dl> 
<dt><b>-e</b><i> PATTERN,<b></b></i><b><b> --exclude</b></b><i><b> PATTERN</b></i></dt> 
<dd>exclude paths matching PATTERN</dd> 
<dt><b>--exclude-from</b><i> EXCLUDEFILE</i></dt> 
<dd>read exclude patterns from EXCLUDEFILE, one per line</dd> 
<dt><b>--pattern</b><i> PATTERN</i></dt> 
<dd>include/exclude paths matching PATTERN</dd> 
<dt><b>--patterns-from</b><i> PATTERNFILE</i></dt> 
<dd>read include/exclude patterns from PATTERNFILE, one per line</dd> 
<dt><b>--strip-components</b><i> NUMBER</i></dt> 
<dd>Remove the specified number of leading path elements. Paths with fewer elements will be silently skipped.</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
