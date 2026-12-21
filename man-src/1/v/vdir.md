---

title: "vdir(1)"
name: "vdir"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vdir/"
description: "vdir – list directory contents"
---

<p>vdir – list directory contents</p> <h2>SYNOPSIS</h2>
<pre><code>vdir [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>List information about the FILEs (the current directory by default). Sort entries alphabetically if none of <b>-cftuvSUX</b> nor <b>--sort</b> is specified.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>do not ignore entries starting with .</dd> 
<dt><b>-A, --almost-all</b></dt> 
<dd>do not list implied . and ..</dd> 
<dt><b>--author</b></dt> 
<dd>with <b>-l</b>, print the author of each file</dd> 
<dt><b>-b, --escape</b></dt> 
<dd>print C-style escapes for nongraphic characters</dd> 
<dt><b>--block-size=SIZE</b></dt> 
<dd>with <b>-l</b>, scale sizes by SIZE when printing them; e.g., '--block-size=M'; see SIZE format below</dd> 
<dt><b>-B, --ignore-backups</b></dt> 
<dd>do not list implied entries ending with ~</dd> 
<dt><b>-c</b></dt> 
<dd>with <b>-lt</b>: sort by, and show, ctime (time of last change of file status information); with <b>-l</b>: show ctime and sort by name; otherwise: sort by ctime, newest first</dd> 
<dt><b>-C</b></dt> 
<dd>list entries by columns</dd> 
<dt><b>--color[=WHEN]</b></dt> 
<dd>color the output WHEN; more info below</dd> 
<dt><b>-d, --directory</b></dt> 
<dd>list directories themselves, not their contents</dd> 
<dt><b>-D, --dired</b></dt> 
<dd>generate output designed for Emacs' dired mode</dd> 
<dt><b>-f</b></dt> 
<dd>same as <b>-a</b> <b>-U</b></dd> 
<dt><b>-F, --classify[=WHEN]</b></dt> 
<dd>append indicator (one of */=&gt;@|) to entries WHEN</dd> 
<dt><b>--file-type</b></dt> 
<dd>like <b>-F</b>, except do not append '*'</dd> 
<dt><b>--format=WORD</b></dt> 
<dd>across,horizontal (<b>-x</b>), commas (<b>-m</b>), long (<b>-l</b>), single-column (<b>-1</b>), verbose (<b>-l</b>), vertical (<b>-C</b>)</dd> 
<dt><b>--full-time</b></dt> 
<dd>like <b>-l</b> <b>--time-style</b>=<i>full-iso</i></dd> 
<dt><b>-g</b></dt> 
<dd>like <b>-l</b>, but do not list owner</dd> 
<dt><b>--group-directories-first</b></dt> 
<dd>group directories before files</dd> 
<dt><b>-G, --no-group</b></dt> 
<dd>in a long listing, don't print group names</dd> 
<dt><b>-h, --human-readable</b></dt> 
<dd>with <b>-l</b> and <b>-s</b>, print sizes like 1K 234M 2G etc.</dd> 
<dt><b>--si</b></dt> 
<dd>likewise, but use powers of 1000 not 1024</dd> 
<dt><b>-H, --dereference-command-line</b></dt> 
<dd>follow symbolic links listed on the command line</dd> 
<dt><b>--dereference-command-line-symlink-to-dir</b></dt> 
<dd>follow each command line symbolic link that points to a directory</dd> 
<dt><b>--hide=PATTERN</b></dt> 
<dd>do not list implied entries matching shell PATTERN (overridden by <b>-a</b> or <b>-A</b>)</dd> 
<dt><b>--hyperlink[=WHEN]</b></dt> 
<dd>hyperlink file names WHEN</dd> 
<dt><b>--indicator-style=WORD</b></dt> 
<dd>append indicator with style WORD to entry names: none (default), slash (<b>-p</b>), file-type (<b>--file-type</b>), classify (<b>-F</b>)</dd> 
<dt><b>-i, --inode</b></dt> 
<dd>print the index number of each file</dd> 
<dt><b>-I, --ignore=PATTERN</b></dt> 
<dd>do not list implied entries matching shell PATTERN</dd> 
<dt><b>-k, --kibibytes</b></dt> 
<dd>default to 1024-byte blocks for file system usage; used only with <b>-s</b> and per directory totals</dd> 
<dt><b>-l</b></dt> 
<dd>use a long listing format</dd> 
<dt><b>-L, --dereference</b></dt> 
<dd>when showing file information for a symbolic link, show information for the file the link references rather than for the link itself</dd> 
<dt><b>-m</b></dt> 
<dd>fill width with a comma separated list of entries</dd> 
<dt><b>-n, --numeric-uid-gid</b></dt> 
<dd>like <b>-l</b>, but list numeric user and group IDs</dd> 
<dt><b>-N, --literal</b></dt> 
<dd>print entry names without quoting</dd> 
<dt><b>-o</b></dt> 
<dd>like <b>-l</b>, but do not list group information</dd> 
<dt><b>-p, --indicator-style=slash</b></dt> 
<dd>append / indicator to directories</dd> 
<dt><b>-q, --hide-control-chars</b></dt> 
<dd>print ? instead of nongraphic characters</dd> 
<dt><b>--show-control-chars</b></dt> 
<dd>show nongraphic characters as-is; the default, unless program is 'ls' and output is a terminal</dd> 
<dt><b>-Q, --quote-name</b></dt> 
<dd>enclose entry names in double quotes</dd> 
<dt><b>--quoting-style=WORD</b></dt> 
<dd>use quoting style WORD for entry names: literal, locale, shell, shell-always, shell-escape, shell-escape-always, c, escape (overrides QUOTING_STYLE environment variable)</dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>reverse order while sorting</dd> 
<dt><b>-R, --recursive</b></dt> 
<dd>list subdirectories recursively</dd> 
<dt><b>-s, --size</b></dt> 
<dd>print the allocated size of each file, in blocks</dd> 
<dt><b>-S</b></dt> 
<dd>sort by file size, largest first</dd> 
<dt><b>--sort=WORD</b></dt> 
<dd>change default 'name' sort to WORD: none (<b>-U</b>), size (<b>-S</b>), time (<b>-t</b>), version (<b>-v</b>), extension (<b>-X</b>), name, width</dd> 
<dt><b>--time=WORD</b></dt> 
<dd>select which timestamp used to display or sort; access time (<b>-u</b>): atime, access, use; metadata change time (<b>-c</b>): ctime, status; modified time (default): mtime, modification; birth time: birth, creation; with <b>-l</b>, WORD determines which time to show; with <b>--sort</b>=<i>time</i>, sort by WORD (newest first)</dd> 
<dt><b>--time-style=TIME_STYLE</b></dt> 
<dd>time/date format with <b>-l</b>; see TIME_STYLE below</dd> 
<dt><b>-t</b></dt> 
<dd>sort by time, newest first; see <b>--time</b></dd> 
<dt><b>-T, --tabsize=COLS</b></dt> 
<dd>assume tab stops at each COLS instead of 8</dd> 
<dt><b>-u</b></dt> 
<dd>with <b>-lt</b>: sort by, and show, access time; with <b>-l</b>: show access time and sort by name; otherwise: sort by access time, newest first</dd> 
<dt><b>-U</b></dt> 
<dd>do not sort directory entries</dd> 
<dt><b>-v</b></dt> 
<dd>natural sort of (version) numbers within text</dd> 
<dt><b>-w, --width=COLS</b></dt> 
<dd>set output width to COLS. 0 means no limit</dd> 
<dt><b>-x</b></dt> 
<dd>list entries by lines instead of by columns</dd> 
<dt><b>-X</b></dt> 
<dd>sort alphabetically by entry extension</dd> 
<dt><b>-Z, --context</b></dt> 
<dd>print any security context of each file</dd> 
<dt><b>--zero</b></dt> 
<dd>end each output line with NUL, not newline</dd> 
<dt><b>-1</b></dt> 
<dd>list one file per line</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>The SIZE argument is an integer and optional unit (example: 10K is 10*1024). Units are K,M,G,T,P,E,Z,Y,R,Q (powers of 1024) or KB,MB,... (powers of 1000). Binary prefixes can be used, too: KiB=K, MiB=M, and so on.</p>
<p>The TIME_STYLE argument can be full-iso, long-iso, iso, locale, or +FORMAT. FORMAT is interpreted like in <b><a href="/docs/linux/man/1-date/">date</a></b>(1). If FORMAT is FORMAT1&lt;newline&gt;FORMAT2, then FORMAT1 applies to non-recent files and FORMAT2 to recent files. TIME_STYLE prefixed with 'posix-' takes effect only outside the POSIX locale. Also the TIME_STYLE environment variable sets the default style to use.</p>
<p>The WHEN argument defaults to 'always' and can also be 'auto' or 'never'.</p>
<p>Using color to distinguish file types is disabled both by default and with <b>--color</b>=<i>never</i>. With <b>--color</b>=<i>auto</i>, ls emits color codes only when standard output is connected to a terminal. The LS_COLORS environment variable can change the settings. Use the <b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1) command to set it.</p> <h3>Exit status:</h3>
<dl> 
<dt>0</dt> 
<dd>if OK,</dd> 
<dt>1</dt> 
<dd>if minor problems (e.g., cannot access subdirectory),</dd> 
<dt>2</dt> 
<dd>if serious trouble (e.g., cannot access command-line argument).</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Richard M. Stallman and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/vdir&gt; <br/> or available locally via: info '(coreutils) vdir invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
