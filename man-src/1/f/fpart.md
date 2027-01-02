---
title: "fpart(1)"
name: "fpart"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fpart/"
description: "fpart – Sort and pack files into partitions"
---

<p><code>fpart</code> – Sort and pack files into partitions</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fpart</code></td> <td>[<code>-h</code>] [<code>-V</code>] <code>-n</code> <var>num</var> | <code>-f</code> <var>files</var> | <code>-s</code> <var>size</var> [<code>-i</code> <var>infile</var>] [<code>-a</code>] [<code>-o</code> <var>outfile</var>] [<code>-0</code>] [<code>-e</code>] [<code>-P</code>] [<code>-v</code>] [<code>-l</code>] [<code>-b</code>] [<code>-y</code> <var>pattern</var>] [<code>-Y</code> <var>pattern</var>] [<code>-x</code> <var>pattern</var>] [<code>-X</code> <var>pattern</var>] [<code>-z</code>] [<code>-zz</code>] [<code>-zzz</code>] [<code>-Z</code>] [<code>-d</code> <var>depth</var>] [<code>-D</code>] [<code>-E</code>] [<code>-L</code>] [<code>-S</code>] [<code>-w</code> <var>cmd</var>] [<code>-W</code> <var>cmd</var>] [<code>-R</code> <var>cmd</var>] [<code>-p</code> <var>num</var>] [<code>-q</code> <var>num</var>] [<code>-r</code> <var>num</var>] [<var>FILE or DIR...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>fpart</code> utility helps you sort file trees and pack them into bags (called &quot;partitions&quot;).</p> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print help</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print version</dd>
</dl> <h2>PARTITION CONTROL</h2>
<dl> 
<dt><code>-n</code> <var>num</var>, <code>--parts</code> <var>num</var></dt> 
<dd>Create exactly <var>num</var> partitions and try to generate partitions with the same size and number of files. This option cannot be used in conjunction with <code>-f</code>, <code>-s</code> or <code>-L</code>.</dd> 
<dt><code>-f</code> <var>files</var>, <code>--files</code> <var>files</var></dt> 
<dd>Create partitions containing at most <var>files</var> files or directories. This option can be used in conjunction with <code>-s</code> and <code>-L</code>.</dd> 
<dt><code>-s</code> <var>size</var>, <code>--size</code> <var>size</var></dt> 
<dd>Create partitions with a maximum size of <var>size</var> bytes. With this option, a special partition 0 may be used to handle files that do not fit in a regular partition, given the provided <var>size</var> limit. This option can be used in conjunction with <code>-f</code> and <code>-L</code>. You can use a human-friendly unit suffix here (k, m, g, t, p).</dd>
</dl> <h2>INPUT CONTROL</h2>
<dl> 
<dt><code>-i</code> <var>infile</var></dt> 
<dd>Read file list from <var>infile</var>. If <var>infile</var> is “<code>-</code>”, then list is read from stdin.</dd> 
<dt><code>-a</code>, <code>--arbitrary</code></dt> 
<dd>Input contains arbitrary values; just sort them (do not crawl filesystem). Input must follow the “<code>size(blank)path</code>” scheme. This option is incompatible with crawling-related options.</dd>
</dl> <h2>OUTPUT CONTROL</h2>
<dl> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>Output partitions' contents to <var>outfile</var> template. Multiple files will be generated given that template. Each <var>outfile</var> will get partition number as a suffix. If <var>outfile</var> is “<code>-</code>”, then partitions will be printed to stdout, with partition number used as a prefix (so you can grep partitions you are interested in, or do whatever you want).</dd> 
<dt><code>-0</code></dt> 
<dd>End filenames with a null (’\0’) character when using option <code>-o</code>.</dd> 
<dt><code>-e</code></dt> 
<dd>When adding directories (see DIRECTORY HANDLING ), add a trailing “<code>/</code>” to each directory entry.</dd> 
<dt><code>-P</code></dt> 
<dd>Add parent directories when closing partitions. That option can be used in conjunction with <code>-zzz</code> to produce partitions that can be synchronized <b>in parallel</b> with tools such as <a href="/docs/linux/man/1-cpio/">cpio</a>(1), <a href="/docs/linux/man/1-pax/">pax</a>(1) or <a href="/docs/linux/man/1-tar/">tar</a>(1). Adding parent directories at the end of each partition ensures that modification times get reapplied to directories whatever the processing order of partitions is. Directories added that way are 0-sized and <b>not</b> subject to partition counters (for example, a file limit given using option <code>-f</code> will be exceeded by n parent directories). Also, they are not subject to inclusion/exclusion options ( <code>-y</code>, <code>-Y</code>, <code>-x</code>, <code>-X</code>) and they always have a trailing “<code>/</code>” even if option <code>-e</code> has not been used (this simplifies symlinks handling as we always want to add targets here, never the links themselves). That option may lead to creating duplicate directory entries when next partition begins with a directory entry that has already been added as a parent when closing the previous partition. Only intermediate partitions will get parent directories added, not the very last one which gets its parents through option <code>-zzz</code> when <a href="/docs/linux/man/3-fts/">fts</a>(3) crawling finishes. Requires live mode (option <code>-L</code>).</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Verbose mode (may be specified more than once).</dd>
</dl> <h2>FILESYSTEM CRAWLING CONTROL</h2>
<dl> 
<dt><code>-l</code></dt> 
<dd>Follow symbolic links (default: do not follow).</dd> 
<dt><code>-b</code></dt> 
<dd>Do not cross filesystem boundaries (default: cross).</dd> 
<dt><code>-y</code> <var>pattern</var>, <code>--include</code> <var>pattern</var></dt> 
<dd>Include files or directories matching <var>pattern</var> only (and discard all other files). This option may be specified several times. <var>Pattern</var> may be a leaf (file or directory) name or a specific path. Shell pattern matching characters (“<code>[</code>”, “<code>]</code>”, “<code>*</code>”, “<code>?</code>”) may be used. Include patterns are ignored when computing size of directories.</dd> 
<dt><code>-Y</code> <var>pattern</var></dt> 
<dd>Same as <code>-y</code> but case insensitive. This option may not be available on your platform (at least FreeBSD and GNU/Linux support it, Solaris does not).</dd> 
<dt><code>-x</code> <var>pattern</var>, <code>--exclude</code> <var>pattern</var></dt> 
<dd>Exclude files or directories matching <var>pattern</var>. This option can be used in conjunction with <code>-y</code> and <code>-Y</code>. In this case, exclusion is performed after. This option may be specified several times. <var>Pattern</var> may be a leaf (file or directory) name or a specific path. Shell pattern matching characters (“<code>[</code>”, “<code>]</code>”, “<code>*</code>”, “<code>?</code>”) may be used. Exclude patterns also apply when computing size of directories.</dd> 
<dt><code>-X</code> <var>pattern</var></dt> 
<dd>Same as <code>-x</code> but case insensitive. This option may not be available on your platform (at least FreeBSD and GNU/Linux support it, Solaris does not).</dd>
</dl> <h2>DIRECTORY HANDLING</h2>
<dl> 
<dt><code>-z</code></dt> 
<dd>Pack empty directories. By default, fpart will pack files only (except when using the <code>-d</code> or <code>-D</code> options). This option can be useful for tools such as <a href="/docs/linux/man/1-rsync/">rsync</a>(1) to be able to recreate a full file tree when used with fpart (e.g. using rsync's --files-from option). See the <code>-zz</code> option to also pack un-readable directories.</dd> 
<dt><code>-zz</code></dt> 
<dd>Treat un-readable or erroneous (partly-read) directories as empty, causing them to be packed anyway. Partly-read (non-empty) directories can end up being packed while some of their children have already been packed.</dd> 
<dt><code>-zzz</code></dt> 
<dd>Pack all directories (as empty). Useful when 3rd party tools need directory entries to update them (e.g. <a href="/docs/linux/man/1-cpio/">cpio</a>(1), <a href="/docs/linux/man/1-pax/">pax</a>(1) or <a href="/docs/linux/man/1-tar/">tar</a>(1) ).</dd> 
<dt><code>-Z</code></dt> 
<dd>Pack un-readable/erroneous directories in dedicated partitions. This option helps isolating erroneous parts of a filesystem. Used in conjunction with FPART_PARTERRNO variable, hooks can try to handle or work around the error. Requires live mode (option <code>-L</code>) and option <code>-zz</code> ( or <code>-zzz</code>)</dd> 
<dt><code>-d</code> <var>depth</var></dt> 
<dd>After a certain <var>depth</var>, pack directories instead of files (directories themselves will be added to partitions, instead of their content). You can force a specific file to be packed anyway by listing it on the command line explicitly.</dd> 
<dt><code>-D</code>, <code>--leaf-dirs</code></dt> 
<dd>Implies <code>-z</code>. Pack leaf directories: if a directory contains files only, it will be packed as a single entry. You can force a specific file to be packed anyway by listing it on the command line explicitly.</dd> 
<dt><code>-E</code>, <code>--dirs-only</code></dt> 
<dd>Implies <code>-D</code>. Pack directories only (work on a per-directory basis): in that mode, no file will be packed. Instead, each directory will be packed as a single entry with a size being the sum of all top-level files' sizes. You can force a specific file to be packed anyway by listing it on the command line explicitly.</dd>
</dl> <h2>LIVE MODE</h2>
<dl> 
<dt><code>-L</code>, <code>--live</code></dt> 
<dd>Live mode (default: disabled). When using this mode, partitions will be generated while crawling filesystem. This option saves time and memory but will never produce special partition 0 (see options <code>-s</code> and <code>-S</code> ). As a consequence, it will generate partitions slightly larger than the size specified with option <code>-s</code>. This option can be used in conjunction with options <code>-f</code> and <code>-s</code>, but not with option <code>-n</code>.</dd> 
<dt><code>-S</code></dt> 
<dd>Skip big files (default: disabled). In live mode, no special partition 0 can be produced and big files are added to the current partition as they are found while crawling the filesystem. That can lead to huge partitions. That option makes fpart skip files bigger than the specified maximum partition size (option <code>-s</code> ) and print them to stdout (even when using option <code>-o</code> ) as belonging to a pseudo-partition S (as in 'S'kipped). It allows a consumer to handle them immediately through a separate process (no fpart hook will be executed for skipped files). That option can only be used in Live mode (option <code>-L</code> ), when a maximum partition size has been given (option <code>-s</code> ).</dd> 
<dt><code>-w</code> <var>cmd</var>, <code>--pre-part-cmd</code> <var>cmd</var></dt> 
<dd>When using live mode, execute <var>cmd</var> when starting a new partition (before having opened next output file, if any). <var>cmd</var> is run in a specific environment that provides several variables describing the state of the program: <code>FPART_HOOKTYPE</code> (&quot;pre-part&quot;, &quot;post-part&quot; or &quot;post-run&quot;), <code>FPART_PARTFILENAME</code> (current partition's output file name), <code>FPART_PARTNUMBER</code> (current partition number), <code>FPART_PARTSIZE</code> (current partition's size), <code>FPART_TOTALSIZE</code> (total partitions' size), <code>FPART_PARTNUMFILES</code> (number of files packed in current partition), <code>FPART_TOTALNUMFILES</code> (total number of files packed so far), <code>FPART_PARTERRNO</code> (0 if every single partition's entry has been read without error, else last erroneous entry's errno. For error detection to work properly, you may need to rebuild fpart using embedded <a href="/docs/linux/man/3-fts/">fts</a>(3) library, depending on the version shipped with your OS), <code>FPART_PID</code> (PID of fpart), <code>FPART_TOTALNUMPARTS</code> (total number of partitions generated so far). Variables may or may not be defined, depending on requested options and current partition's state when the hook is triggered. Hooks are executed in a synchronous way while crawling filesystem, so 1) avoid executing commands that take a long time to return as it slows down filesystem crawling and 2) do not presume cwd (PWD) is the one fpart has been started in, as it is regularly changed to speed up crawling (i.e. use absolute paths within hooks). Size-related variables are affected by preloading, overloading and rounding options.</dd> 
<dt><code>-W</code> <var>cmd</var>, <code>--post-part-cmd</code> <var>cmd</var></dt> 
<dd>Same as <code>-w</code>, but executes <var>cmd</var> when finishing a partition (after having closed last output file, if any).</dd> 
<dt><code>-R</code> <var>cmd</var>, <code>--post-run-cmd</code> <var>cmd</var></dt> 
<dd>Same as <code>-w</code> and <code>-W</code> but executes <var>cmd</var> just once before exiting. Note that only FPART_TOTALSIZE and FPART_TOTALNUMFILES environment variables are available in post-run hooks.</dd>
</dl> <h2>SIZE HANDLING</h2>
<dl> 
<dt><code>-p</code> <var>num</var></dt> 
<dd>Preload each partition with <var>num</var> bytes. You can use a human-friendly unit suffix here (k, m, g, t, p).</dd> 
<dt><code>-q</code> <var>num</var></dt> 
<dd>Overload each file size with <var>num</var> bytes. You can use a human-friendly unit suffix here (k, m, g, t, p).</dd> 
<dt><code>-r</code> <var>num</var></dt> 
<dd>Round each file size up to next <var>num</var> bytes multiple. This option can be used in conjunction with overloading, which is done *before* rounding. You can use a human-friendly unit suffix here (k, m, g, t, p).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are some examples:</p>
<dl> 
<dt><code>fpart -n 3 -o var-parts /var</code></dt> 
<dd>Produce 3 partitions, with (hopefully) the same size and number of files. Three files: var-parts.1, var-parts.2 and var-parts.3 are generated as output.</dd> 
<dt><code>fpart -s 4724464025 -o music-parts /path/to/music ./*.mp3</code></dt> 
<dd>Produce partitions of 4.4 GB, containing music files from /path/to/music as well as MP3 files from current directory; with such a partition size, each partition content will be ready to be burnt to a DVD. Files music-parts.0 to music-parts.n, are generated as output.</dd> 
<dt><code>find /usr ! -type d | fpart -f 10000 -i - /home | grep '^1 '</code></dt> 
<dd>Produce partitions containing 10000 files each by examining /usr first and then /home and display only partition 1 on stdout.</dd> 
<dt><code>du * | fpart -n 2 -a</code></dt> 
<dd>Produce two partitions by using <a href="/docs/linux/man/1-du/">du</a>(1) output. Fpart will not examine the file system but instead use arbitrary values printed by <a href="/docs/linux/man/1-du/">du</a>(1) and sort them.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-du/">du</a>(1), <a href="/docs/linux/man/1-find/">find</a>(1), fpsync(1), <a href="/docs/linux/man/1-grep/">grep</a>(1), <a href="/docs/linux/man/1-rsync/">rsync</a>(1)</p> <h2>AUTHOR, AVAILABILITY</h2>
<p>Fpart has been written by Ganaël LAPLANCHE and is available under the BSD license on <a href="http://contribs.martymac.org">http://contribs.martymac.org</a></p> <h2>BUGS</h2>
<p>No bug known (yet).</p>
