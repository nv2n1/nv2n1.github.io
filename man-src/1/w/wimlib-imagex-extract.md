---

title: "wimlib-imagex-extract(1)"
name: "wimlib-imagex-extract"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-extract/"
description: "wimextract – Extract files from a WIM image"
---

<p>wimextract – Extract files from a WIM image</p> <h2>SYNOPSIS</h2>
<pre><code>wimextract WIMFILE IMAGE [(PATH | @LISTFILE)...] [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimextract</b>, or equivalently <b>wimlib-imagex extract</b>, extracts one or more files or directory trees from the specified <i>IMAGE</i> contained in the Windows Imaging (WIM) archive <i>WIMFILE</i>.</p>
<p><b>wimextract</b> is intended for extracting only a subset of a WIM image. If you want to extract or &quot;apply&quot; a full WIM image to a directory or NTFS volume, use <b>wimapply</b>(1) instead.</p>
<p><i>IMAGE</i> specifies the image in <i>WIMFILE</i> from which to extract the files or directory trees. It may be the 1-based index of an image or the name of an image. It may be omitted if <i>WIMFILE</i> contains only one image. You can use <b>wiminfo</b>(1) to list the images contained in <i>WIMFILE</i>.</p>
<p>If no additional arguments are given, the entire WIM image is extracted. Otherwise, each additional argument is interpreted as a <i>PATH</i> if it does not begin with the '@' character, or a <i>LISTFILE</i> if it does. Each <i>PATH</i> specifies a file or directory tree within the WIM image to extract, whereas each <i>LISTFILE</i> specifies a file that itself contains a list of paths to extract. If a <i>LISTFILE</i> is &quot;-&quot; (i.e. the whole argument is &quot;@-&quot;), then the listfile is read from standard input. See <b>PATHS AND LISTFILES</b> for more details.</p>
<p>By default, files and directories are extracted to the current directory. Use <b>--dest-dir</b> to select a different destination directory. Alternatively, use <b>--to-stdout</b> to extract a file to standard output to pipe into another program.</p>
<p>A file or directory extracted from a <i>PATH</i> argument is by default extracted directly into the destination directory, whereas a file or directory extracted from a <i>LISTFILE</i> argument is by default extracted into the destination directory in such a way that the archive's directory structure is preserved. Use <b>--preserve-dir-structure</b> to always get the latter behavior.</p>
<p><b>wimextract</b> supports extracting files and directory trees from stand-alone WIMs as well as split WIMs. See <b>SPLIT WIMS</b>.</p> <h2>PATHS AND LISTFILES</h2>
<p>Each path, including those on the command line and those in listfiles, must be specified as an absolute path starting from the root of the WIM image, like those output by <b>wimdir</b>(1). However, path separators may be either forward or backward slashes, and the leading slash is optional.</p>
<p>On Windows, by default paths are treated case-insensitively, whereas on UNIX-like systems, by default paths are treated case-sensitively. In either case, the default behavior may be overridden through the <b>WIMLIB_IMAGEX_IGNORE_CASE</b> environmental variable, as documented in <b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1).</p>
<p>By default, each path may contain the wildcard characters '?' and '*'. The '?' character matches any non-path-separator character, whereas the '*' character matches zero or more non-path-separator characters. Consequently, a single wildcard path, or &quot;glob&quot;, may expand to multiple actual files or directories. Use the <b>--no-globs</b> option to disable wildcard matching and search for each path literally.</p>
<p>Each <i>LISTFILE</i> must be a text file (UTF-8 or UTF-16LE encoded; plain ASCII is also fine) that contains a list of paths to extract, one per line. Wildcard characters are allowed by default. The following demonstrates an example listfile:</p>
 <pre>; This is a comment (begins with semicolon)
# This is also a comment (begins with number sign)
/Users
/Windows/explorer.exe
/Windows/System32/en-US/*
; Both forward and backslashes are valid.
; It's not necessary to quote paths containing internal spaces.
\Program Files\A*
; Leading and trailing whitespace is ignored
    \Windows\notepad*
</pre> <h2>SPLIT WIMS</h2>
<p>You may use <b>wimextract</b> to extract files or directory trees from a split WIM. This uses the <b>--refs</b>=&quot;<i>GLOB</i>&quot; option in the same way as in other commands such as <b>wimapply</b>. See <b>wimapply</b>(1) for more details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>Before extracting the files, verify the integrity of <i>WIMFILE</i> if it contains extra integrity information.</dd> 
<dt><b>--ref</b>=&quot;<i>GLOB</i>&quot;</dt> 
<dd>File glob of additional WIMs or split WIM parts to reference resources from. See <b>SPLIT_WIMS</b>. Note: <i>GLOB</i> is listed in quotes because it is interpreted by <b>wimextract</b> and may need to be quoted to protect against shell expansion.</dd> 
<dt><b>--dest-dir</b>=<i>DIR</i></dt> 
<dd>Extract the files and directories to the directory <i>DIR</i> instead of to the current working directory.</dd> 
<dt><b>--to-stdout</b></dt> 
<dd>Extract the files to standard output instead of to the filesystem. This can only be provided if all the specified paths are to regular files (not directories or reparse points). If present, named data streams are not extracted.</dd> 
<dt><b>--unix-data</b></dt> 
<dd>See the documentation for this option to <b>wimapply</b>(1).</dd> 
<dt><b>--no-acls</b></dt> 
<dd>See the documentation for this option to <b>wimapply</b>(1).</dd> 
<dt><b>--strict-acls</b></dt> 
<dd>See the documentation for this option to <b>wimapply</b>(1).</dd> 
<dt><b>--no-attributes</b></dt> 
<dd>See the documentation for this option to <b>wimapply</b>(1).</dd> 
<dt><b>--include-invalid-names</b></dt> 
<dd>See the documentation for this option to <b>wimapply</b>(1).</dd> 
<dt><b>--no-globs</b></dt> 
<dd>Do not recognize wildcard characters in paths. Each path will be searched for literally. In addition, if case insensitivity is enabled, do not allow a single path to match multiple files with the same case-insensitive name but different case-sensitive names.</dd>
<dd><b>--no-wildcards</b> is also accepted as an alias for this option.</dd></dl>
<dl> 
<dt><b>--nullglob</b></dt> 
<dd>If a glob does not match any files, ignore it and print a warning instead of failing with an error. In other words, this option allows a glob to successfully match zero files.</dd>
<dd>This option also affects paths that do not contain wildcard characters, since such paths are still considered globs unless <b>--no-globs</b> is enabled. If case-insensitivity is enabled, such a glob could match multiple files with the same case-insensitive name but different case-sensitive names, whereas a non-glob path (with <b>--no-globs</b>) can match at most one file.</dd></dl>
<dl> 
<dt><b>--preserve-dir-structure</b></dt> 
<dd>When extracting paths, preserve the archive directory structure instead of extracting the file or directory tree named by each path directly to the destination directory. Note: <b>--preserve-dir-structure</b> is already the default behavior for paths in listfiles, but not paths directly specified on the command line.</dd> 
<dt><b>--wimboot</b></dt> 
<dd>See the documentation for this option to <b>wimapply</b>(1).</dd> 
<dt><b>--compact</b>=<i>FORMAT</i></dt> 
<dd>See the documentation for this option to <b>wimapply</b>(1).</dd> 
<dt><b>--recover-data</b></dt> 
<dd>See the documentation for this option to <b>wimapply</b>(1).</dd>
</dl> <h2>NOTES</h2>
<p>See <b>wimapply</b>(1) for information about what data and metadata are extracted on UNIX-like systems versus on Windows.</p>
<p>Reparse-point fixups (a.k.a. changing absolute symbolic links and junctions to point within the extraction location) are never done by <b>wimextract</b>. Use <b>wimapply</b> if you want this behavior.</p>
<p>Unlike <b>wimapply</b>, <b>wimextract</b> does not support extracting files directly to an NTFS volume using libntfs-3g.</p> <h2>EXAMPLES</h2>
<p>Extract a file from the first image in &quot;boot.wim&quot; to the current directory:</p> <p>wimextract boot.wim 1 /Windows/System32/notepad.exe</p> <p>Extract a file from the first image in &quot;boot.wim&quot; to standard output:</p> <p>wimextract boot.wim 1 /Windows/System32/notepad.exe --to-stdout</p> <p>Extract a file from the first image in &quot;boot.wim&quot; to the specified directory:</p> <p>wimextract boot.wim 1 /Windows/System32/notepad.exe \ <br/>
</p>
<p>--dest-dir=somedir</p> <p>Extract the &quot;sources&quot; directory from the first image in &quot;boot.wim&quot; to the current directory:</p> <p>wimextract boot.wim 1 /sources</p> <p>Extract multiple files and directories in one command:</p> <p>wimextract boot.wim 1 /Windows/Fonts \ <br/>
</p>
<p>/sources /Windows/System32/cmd.exe</p> <p>Extract many files to the current directory using a wildcard pattern:</p> <p>wimextract install.wim 1 &quot;/Windows/Fonts/*.ttf&quot;</p> <p>Extract files using a list file:</p> <p>wimextract install.wim 1 @files.txt</p> <p> <br/> ... where files.txt could be something like:</p>
 <pre>Windows\System32\*.*
Windows\System32\??-??\*.*
Windows\System32\en-US\*.*</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wimapply</b>(1) <b>wimdir</b>(1) <b>wiminfo</b>(1)</p>
