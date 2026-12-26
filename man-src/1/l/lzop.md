---

title: "lzop(1)"
name: "lzop"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lzop/"
description: "lzop – compress or expand files"
---

<p>lzop – compress or expand files</p> <h2>ABSTRACT</h2>
<p><b>lzop</b> is a file compressor very similar to <b>gzip</b>. <b>lzop</b> favors speed over compression ratio.</p> <h2>SYNOPSIS</h2>
<p>lzop [ command ] [ options ] [ filename ... ]</p><p>lzop [-dxlthIVL19] [-qvcfFnNPkU] [-o file] [-p[path]] [-S suffix] [filename ...]</p><h2>DESCRIPTION</h2>
<p><b>lzop</b> reduces the size of the named files. Whenever possible, each file is compressed into one with the extension <b>.lzo</b>, while keeping the same ownership modes, access and modification times. If no files are specified, or if a file name is &quot;-&quot;, lzop tries to compress the standard input to the standard output. lzop will only attempt to compress regular files or symbolic links to regular files. In particular, it will ignore directories.</p>
<p>If the compressed file name is too long for its file system, <b>lzop</b> truncates it.</p>
<p>Compressed files can be restored to their original form using <b>lzop -d</b>. <b>lzop -d</b> takes a list of files on its command line and decompresses each file whose name ends with <b>.lzo</b> and which begins with the correct magic number to an uncompressed file without the original extension. <b>lzop -d</b> also recognizes the special extension <b>.tzo</b> as shorthand for <b>.tar.lzo</b>. When compressing, lzop uses the <b>.tzo</b> extension if necessary instead of truncating a file with a <b>.tar</b> extension.</p>
<p><b>lzop</b> stores the original file name, mode and time stamp in the compressed file. These can be used when decompressing the file with the <b>-d</b> option. This is useful when the compressed file name was truncated or when the time stamp was not preserved after a file transfer.</p>
<p><b>lzop</b> preserves the ownership, mode and time stamp of files when compressing. When decompressing lzop restores the mode and time stamp if present in the compressed files. See the options <b>-n</b>, <b>-N</b>, <b>--no-mode</b> and <b>--no-time</b> for more information.</p>
<p><b>lzop</b> always keeps original files unchanged unless you use the option <b>-U</b>.</p>
<p><b>lzop</b> uses the <i>LZO data compression library</i> for compression services. The amount of compression obtained depends on the size of the input and the distribution of common substrings. Typically, text such as source code or English is compressed into 40-50% of the original size, and large files usually compress much better than small ones. Compression and decompression speed is generally much faster than that achieved by <b>gzip</b>, but compression ratio is worse.</p> <h3>COMPRESSION LEVELS</h3>
<p>lzop offers the following compression levels of the LZO1X algorithm:</p>
<dl> 
<dt>-3</dt> 
<dd>the default level offers pretty fast compression. -2, -3, -4, -5 and -6 are currently all equivalent - this may change in a future release.</dd> 
<dt>-1, --fast</dt> 
<dd>can be even a little bit faster in some cases - but most times you won't notice the difference</dd> 
<dt>-7, -8, -9, --best</dt> 
<dd>these compression levels are mainly intended for generating pre-compressed data - especially <b>-9</b> can be somewhat slow</dd>
</dl>
<p>Decompression is <i>very</i> fast for all compression levels, and decompression speed is not affected by the compression level.</p> <h2>MAIN COMMAND</h2>
<p>If no other command is given then lzop defaults to compression (using compression level -3).</p>
<dl> 
<dt>-#, --fast, --best</dt> 
<dd>Regulate the speed of compression using the specified digit <b>#</b>, where -1 or --fast indicates the fastest compression method (less compression) and -9 or --best indicates the slowest compression method (best compression). The default compression level is -3.</dd> 
<dt>-d, --decompress, --uncompress</dt> 
<dd>Decompress. Each file will be placed into same the directory as the compressed file.</dd> 
<dt>-x, --extract</dt> 
<dd>Extract compressed files to the current working directory. This is the same as '-dPp'.</dd> 
<dt>-t, --test</dt> 
<dd>Test. Check the compressed file integrity.</dd> 
<dt>-l, --list</dt> 
<dd>For each compressed file, list the following fields:  <pre>  method: compression method
  compressed: size of the compressed file
  uncompr.: size of the uncompressed file
  ratio: compression ratio
  uncompressed_name: name of the uncompressed file
    </pre> <p>In combination with the --verbose option, the following fields are also displayed:</p>  <pre>  date &amp; time: time stamp for the uncompressed file
    </pre> <p>With --name, the uncompressed name, date and time are those stored within the compress file if present.</p> <p>With --verbose, the size totals and compression ratio for all files is also displayed. With --quiet, the title and totals lines are not displayed.</p> <p>Note that lzop defines compression ratio as compressed_size / uncompressed_size.</p> </dd> 
<dt>--ls, --ls=<i>FLAGS</i></dt> 
<dd>List each compressed file in a format similar to <b>ls -ln</b>. <p>The following flags are currently honoured: <br/> F Append a '*' for executable files. <br/> G Inhibit display of group information. <br/> Q Enclose file names in double quotes.</p> </dd> 
<dt>--info</dt> 
<dd>For each compressed file, list the internal header fields.</dd> 
<dt>-I, --sysinfo</dt> 
<dd>Display information about the system and quit.</dd> 
<dt>-L, --license</dt> 
<dd>Display the lzop license and quit.</dd> 
<dt>-h, -H, --help</dt> 
<dd>Display a help screen and quit.</dd> 
<dt>-V</dt> 
<dd>Version. Display the version number and compilation options and quit.</dd> 
<dt>--version</dt> 
<dd>Version. Display the version number and quit.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-c, --stdout, --to-stdout</dt> 
<dd>Write output on standard output. If there are several input files, the output consists of a sequence of independently (de)compressed members. To obtain better compression, concatenate all input files before compressing them.</dd> 
<dt>-o <i>FILE</i>, --output=<i>FILE</i></dt> 
<dd>Write output to the file <i>FILE</i>. If there are several input files, the output consists of a sequence of independently (de)compressed members.</dd> 
<dt>-p, -p<i>DIR</i>, --path=<i>DIR</i></dt> 
<dd>Write output files into the directory <i>DIR</i> instead of the directory determined by the input file. If <i>DIR</i> is omitted, then write to the current working directory.</dd> 
<dt>-f, --force</dt> 
<dd>Force lzop to  <pre> - overwrite existing files
 - (de-)compress from stdin even if it seems a terminal
 - (de-)compress to stdout even if it seems a terminal
 - allow option -c in combination with -U
    </pre> <p>Using <b>-f</b> two or more times forces things like</p>  <pre> - compress files that already have a .lzo suffix
 - try to decompress files that do not have a valid suffix
 - try to handle compressed files with unknown header flags
    </pre> <p>Use with care.</p> </dd> 
<dt>-F, --no-checksum</dt> 
<dd>Do not store or verify a checksum of the uncompressed file when compressing or decompressing. This speeds up the operation of lzop a little bit (especially when decompressing), but as unnoticed data corruption can happen in case of damaged compressed files the usage of this option is not generally recommended. Also, a checksum is always stored when compressing with one of the slow compression levels (-7, -8 or -9), regardless of this option.</dd> 
<dt>-n, --no-name</dt> 
<dd>When decompressing, do not restore the original file name if present (remove only the lzop suffix from the compressed file name). This option is the default under UNIX.</dd> 
<dt>-N, --name</dt> 
<dd>When decompressing, restore the original file name if present. This option is useful on systems which have a limit on file name length. If the original name saved in the compressed file is not suitable for its file system, a new name is constructed from the original one to make it legal. This option is the default under DOS, Windows and OS/2.</dd> 
<dt>-P</dt> 
<dd>When decompressing, restore the original path and file name if present. When compressing, store the relative (and cleaned) path name. This option is mainly useful when using <b>archive mode</b> - see usage examples below.</dd> 
<dt>--no-mode</dt> 
<dd>When decompressing, do not restore the original mode (permissions) saved in the compressed file.</dd> 
<dt>--no-time</dt> 
<dd>When decompressing, do not restore the original time stamp saved in the compressed file.</dd> 
<dt>-S <i>.suf</i>, --suffix=<i>.suf</i></dt> 
<dd>Use suffix <i>.suf</i> instead of <i>.lzo</i>. The suffix must not contain multiple dots and special characters like '+' or '*', and suffixes other than <i>.lzo</i> should be avoided to avoid confusion when files are transferred to other systems.</dd> 
<dt>-k, --keep</dt> 
<dd>Do not delete input files. This is the default.</dd> 
<dt>-U, --unlink, --delete</dt> 
<dd>Delete input files after successful compression or decompression. Use this option to make lzop behave like <b>gzip</b> and <b>bzip2</b>. Note that explicitly giving <b>-k</b> overrides <b>-U</b>.</dd> 
<dt>--crc32</dt> 
<dd>Use a crc32 checksum instead of an adler32 checksum.</dd> 
<dt>--no-warn</dt> 
<dd>Suppress all warnings.</dd> 
<dt>--ignore-warn</dt> 
<dd>Suppress all warnings, and never exit with exit status 2.</dd> 
<dt>-q, --quiet, --silent</dt> 
<dd>Suppress all warnings and decrease the verbosity of some commands like <b>--list</b> or <b>--test</b>.</dd> 
<dt>-v, --verbose</dt> 
<dd>Verbose. Display the name for each file compressed or decompressed. Multiple <b>-v</b> can be used to increase the verbosity of some commands like <b>--list</b> or <b>--test</b>.</dd> 
<dt>--</dt> 
<dd>Specifies that this is the end of the options. Any file name after <b>--</b> will not be interpreted as an option even if it starts with a hyphen.</dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt>--no-stdin</dt> 
<dd>Do not try to read standard input (but a file name &quot;-&quot; will still override this option). In old versions of <b>lzop</b>, this option was necessary when used in cron jobs (which do not have a controlling terminal).</dd> 
<dt>--filter=<i>NUMBER</i></dt> 
<dd>Rarely useful. Preprocess data with a special &quot;multimedia&quot; filter before compressing in order to improve compression ratio. <i>NUMBER</i> must be a decimal number from 1 to 16, inclusive. Using a filter slows down both compression and decompression quite a bit, and the compression ratio usually doesn't improve much either... More effective filters may be added in the future, though. <p>You can try --filter=1 with data like 8-bit sound samples, --filter=2 with 16-bit samples or depth-16 images, etc.</p> <p>Un-filtering during decompression is handled automatically.</p> </dd> 
<dt>-C, --checksum</dt> 
<dd>Deprecated. Only for compatibility with very old versions as lzop now uses a checksum by default. This option will get removed in a future release.</dd> 
<dt>--no-color</dt> 
<dd>Do not use any color escape sequences.</dd> 
<dt>--mono</dt> 
<dd>Assume a mono ANSI terminal. This is the default under UNIX (if console support is compiled in).</dd> 
<dt>--color</dt> 
<dd>Assume a color ANSI terminal or try full-screen access. This is the default under DOS and in a Linux virtual console (if console support is compiled in).</dd>
</dl> <h2>ADVANCED USAGE</h2>
<p>lzop allows you to deal with your files in many flexible ways. Here are some usage examples:</p>
<dl> 
<dt><b>backup mode</b></dt> 
<dd> <pre>  tar --use-compress-program=lzop -cf archive.tar.lzo files..
  This is the recommended mode for creating backups.
  Requires GNU tar or a compatible version which accepts the
  '--use-compress-program=XXX' option.
    </pre> </dd> 
<dt><b>single file mode:</b> individually (de)compress each file</dt> 
<dd> <pre> create
   lzop a.c             -&gt; create a.c.lzo
   lzop a.c b.c         -&gt; create a.c.lzo &amp; b.c.lzo
   lzop -U a.c b.c      -&gt; create a.c.lzo &amp; b.c.lzo and delete a.c &amp; b.c
   lzop *.c
 extract
   lzop -d a.c.lzo      -&gt; restore a.c
   lzop -df a.c.lzo     -&gt; restore a.c, overwrite if already exists
   lzop -d *.lzo
 list
   lzop -l a.c.lzo
   lzop -l *.lzo
   lzop -lv *.lzo       -&gt; be verbose
 test
   lzop -t a.c.lzo
   lzop -tq *.lzo       -&gt; be quiet
    </pre> </dd> 
<dt><b>pipe mode:</b> (de)compress from stdin to stdout</dt> 
<dd> <pre> create
   lzop &lt; a.c &gt; y.lzo
   cat a.c | lzop &gt; y.lzo
   tar -cf - *.c | lzop &gt; y.tar.lzo     -&gt; create a compressed tar file
 extract
   lzop -d &lt; y.lzo &gt; a.c
   lzop -d &lt; y.tar.lzo | tar -xvf -     -&gt; extract a tar file
 list
   lzop -l &lt; y.lzo
   cat y.lzo | lzop -l
   lzop -d &lt; y.tar.lzo | tar -tvf -     -&gt; list a tar file
 test
   lzop -t &lt; y.lzo
   cat y.lzo | lzop -t
    </pre> </dd> 
<dt><b>stdout mode:</b> (de)compress to stdout</dt> 
<dd> <pre> create
   lzop -c a.c &gt; y.lzo
 extract
   lzop -dc y.lzo &gt; a.c
   lzop -dc y.tar.lzo | tar -xvf -      -&gt; extract a tar file
 list
   lzop -dc y.tar.lzo | tar -tvf -      -&gt; list a tar file
    </pre> </dd> 
<dt><b>archive mode:</b> compress/extract multiple files into a single archive file</dt> 
<dd> <pre> create
   lzop a.c b.c -o sources.lzo          -&gt; create an archive
   lzop -P src/*.c -o sources.lzo       -&gt; create an archive, store path name
   lzop -c *.c &gt; sources.lzo            -&gt; another way to create an archive
   lzop -c *.h &gt;&gt; sources.lzo           -&gt; add files to archive
 extract
   lzop -dN sources.lzo
   lzop -x ../src/sources.lzo           -&gt; extract to current directory
   lzop -x -p/tmp &lt; ../src/sources.lzo  -&gt; extract to /tmp directory
 list
   lzop -lNv sources.lzo
 test
   lzop -t sources.lzo
   lzop -tvv sources.lzo                -&gt; be very verbose
    </pre> </dd>
</dl>
<p>If you wish to create a single archive file with multiple members so that members can later be extracted independently, you should prefer a full-featured archiver such as tar. The latest version of GNU tar supports the <b>--use-compress-program=lzop</b> option to invoke lzop transparently. lzop is designed as a complement to tar, not as a replacement.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable <b>LZOP</b> can hold a set of default options for lzop. These options are interpreted first and can be overwritten by explicit command line parameters. For example:</p>

<pre>    for sh/ksh/zsh:    LZOP=&quot;-1v --name&quot;; export LZOP
    for csh/tcsh:      setenv LZOP &quot;-1v --name&quot;
    for DOS/Windows:   set LZOP=-1v --name
</pre>
<p>On Vax/VMS, the name of the environment variable is LZOP_OPT, to avoid a conflict with the symbol set for invocation of the program.</p>
<p>Not all of the options are valid in the environment variable - lzop will tell you.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1)</p>
<p>Precompiled binaries for some platforms are available from the lzop home page.</p>

<pre>    see http://www.oberhumer.com/opensource/lzop/
</pre>
<p>lzop uses the LZO data compression library for compression services.</p>

<pre>    see http://www.oberhumer.com/opensource/lzo/
</pre> <h2>DIAGNOSTICS</h2>
<p>Exit status is normally 0; if an error occurs, exit status is 1. If a warning occurs, exit status is 2 (unless option <b>--ignore-warn</b> is in effect).</p>
<p><b>lzop's</b> diagnostics are intended to be self-explanatory.</p> <h2>BUGS</h2>
<p>No bugs are known. Please report all problems immediately to the author.</p> <h2>AUTHOR</h2>
<p>Markus Franz Xaver Johannes Oberhumer &lt;markus@oberhumer.com&gt; http://www.oberhumer.com/opensource/lzop/</p> <h2>COPYRIGHT</h2>
<p>lzop and the LZO library are Copyright (C) 1996-2017 Markus Franz Xaver Oberhumer &lt;markus@oberhumer.com&gt;. All Rights Reserved.</p>
<p>lzop and the LZO library are distributed under the terms of the GNU General Public License (GPL).</p>
<p>Legal info: If want to integrate lzop into your commercial (backup-)system please carefully read the GNU GPL FAQ at http://www.gnu.org/licenses/gpl-faq.html about possible implications.</p>
