---

title: "du(1)"
name: "du"
section: "1"
letter: "d"
url: "/docs/linux/man/1-du/"
description: "du – estimate file space usage"
---

<p>du – estimate file space usage</p> <h2>SYNOPSIS</h2>
<pre><code>du [OPTION]... [FILE]...
  
  du [OPTION]... --files0-from=F</code></pre><h2>DESCRIPTION</h2>
<p>Summarize device usage of the set of FILEs, recursively for directories.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-0, --null</b></dt> 
<dd>end each output line with NUL, not newline</dd> 
<dt><b>-a, --all</b></dt> 
<dd>write counts for all files, not just directories</dd> 
<dt><b>-A, --apparent-size</b></dt> 
<dd>print apparent sizes rather than device usage; although the apparent size is usually smaller, it may be larger due to holes in ('sparse') files, internal fragmentation, indirect blocks, etc.</dd> 
<dt><b>-B, --block-size=SIZE</b></dt> 
<dd>scale sizes by SIZE before printing them; See SIZE format below; E.g., '-BM' prints sizes in units of 1,048,576 bytes</dd> 
<dt><b>-b, --bytes</b></dt> 
<dd>equivalent to '--apparent-size <b>--block-size</b>=<i>1'</i></dd> 
<dt><b>-c, --total</b></dt> 
<dd>produce a grand total</dd> 
<dt><b>-D, --dereference-args</b></dt> 
<dd>dereference only symlinks that are listed on the command line</dd> 
<dt><b>-d, --max-depth=N</b></dt> 
<dd>print the total for a directory (or file, with <b>--all</b>) only if it is N or fewer levels below the command line argument; <b>--max-depth</b>=<i>0</i> is the same as <b>--summarize</b></dd> 
<dt><b>--files0-from=F</b></dt> 
<dd>summarize device usage of the NUL-terminated file names specified in file F; if F is -, read names from standard input</dd> 
<dt><b>-H</b></dt> 
<dd>equivalent to <b>--dereference-args</b> (<b>-D</b>)</dd> 
<dt><b>-h, --human-readable</b></dt> 
<dd>print sizes in human readable format (e.g., 1K 234M 2G)</dd> 
<dt><b>--inodes</b></dt> 
<dd>list inode usage information instead of block usage</dd> 
<dt><b>-k</b></dt> 
<dd>like <b>--block-size</b>=<i>1K</i></dd> 
<dt><b>-L, --dereference</b></dt> 
<dd>dereference all symbolic links</dd> 
<dt><b>-l, --count-links</b></dt> 
<dd>count sizes many times if hard linked</dd> 
<dt><b>-m</b></dt> 
<dd>like <b>--block-size</b>=<i>1M</i></dd> 
<dt><b>-P, --no-dereference</b></dt> 
<dd>don't follow any symbolic links (this is the default)</dd> 
<dt><b>-S, --separate-dirs</b></dt> 
<dd>for directories do not include size of subdirectories</dd> 
<dt><b>--si</b></dt> 
<dd>like <b>-h</b>, but use powers of 1000 not 1024</dd> 
<dt><b>-s, --summarize</b></dt> 
<dd>display only a total for each argument</dd> 
<dt><b>-t, --threshold=SIZE</b></dt> 
<dd>exclude entries smaller than SIZE if positive, or entries greater than SIZE if negative</dd> 
<dt><b>--time</b></dt> 
<dd>show time of the last modification of any file in the directory, or any of its subdirectories</dd> 
<dt><b>--time=WORD</b></dt> 
<dd>show time as WORD instead of modification time: atime, access, use, ctime or status</dd> 
<dt><b>--time-style=STYLE</b></dt> 
<dd>time/date format with <b>--time</b>; see TIME_STYLE below</dd> 
<dt><b>-X, --exclude-from=FILE</b></dt> 
<dd>exclude files that match any pattern in FILE</dd> 
<dt><b>--exclude=PATTERN</b></dt> 
<dd>exclude files that match PATTERN</dd> 
<dt><b>-x, --one-file-system</b></dt> 
<dd>skip directories on different file systems</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Display values are in units of the first available SIZE from <b>--block-size</b>, and the DU_BLOCK_SIZE, BLOCK_SIZE and BLOCKSIZE environment variables. Otherwise, units default to 1024 bytes (or 512 if POSIXLY_CORRECT is set).</p>
<p>The SIZE argument is an integer and optional unit (example: 10K is 10*1024). Units are K,M,G,T,P,E,Z,Y,R,Q (powers of 1024) or KB,MB,... (powers of 1000). Binary prefixes can be used, too: KiB=K, MiB=M, and so on.</p>
<p>The <b>--time-style</b> STYLE argument can be full-iso, long-iso, iso, or +FORMAT. FORMAT is interpreted like in <b><a href="/docs/linux/man/1-date/">date</a></b>(1). Also the TIME_STYLE environment variable sets the default style to use.</p> <h2>PATTERNS</h2>
<p>PATTERN is a shell pattern (not a regular expression). The pattern <b>?</b> matches any one character, whereas <b>*</b> matches any string (composed of zero, one or multiple characters). For example, <b>*.o</b> will match any files whose names end in <b>.o</b>. Therefore, the command</p>
<dl> 
 
<dd><b>du --exclude='*.o'</b></dd>
</dl>
<p>will skip all files and subdirectories ending in <b>.o</b> (including the file <b>.o</b> itself).</p> <h2>AUTHOR</h2>
<p>Written by Torbjorn Granlund, David MacKenzie, Paul Eggert, and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/du&gt; <br/> or available locally via: info '(coreutils) du invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
