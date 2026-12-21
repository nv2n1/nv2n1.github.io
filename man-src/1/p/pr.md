---

title: "pr(1)"
name: "pr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pr/"
description: "pr – convert text files for printing"
---

<p>pr – convert text files for printing</p> <h2>SYNOPSIS</h2>
<pre><code>pr [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Paginate or columnate FILE(s) for printing.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>+FIRST_PAGE[:LAST_PAGE], --pages=FIRST_PAGE[:LAST_PAGE]</b></dt> 
<dd>begin [stop] printing with page FIRST_[LAST_]PAGE</dd> 
<dt><b>-COLS, --columns=COLS</b></dt> 
<dd>output COLS columns and print columns down, unless <b>-a</b> is used. Balance number of lines in the columns on each page</dd> 
<dt><b>-a, --across</b></dt> 
<dd>print columns across rather than down, used together with <b>-COLUMN</b></dd> 
<dt><b>-c, --show-control-chars</b></dt> 
<dd>use hat notation (^G) and octal backslash notation</dd> 
<dt><b>-d, --double-space</b></dt> 
<dd>double space the output</dd> 
<dt><b>-D, --date-format=FORMAT</b></dt> 
<dd>use FORMAT for the header date</dd> 
<dt><b>-e[CHAR[WIDTH]], --expand-tabs[=CHAR[WIDTH]]</b></dt> 
<dd>expand input CHARs (TABs) to tab WIDTH (8)</dd> 
<dt><b>-F, -f, --form-feed</b></dt> 
<dd>use form feeds instead of newlines to separate pages (by a 3-line page header with <b>-F</b> or a 5-line header and trailer without <b>-F</b>)</dd> 
<dt><b>-h, --header=HEADER</b></dt> 
<dd>use a centered HEADER instead of filename in page header, <b>-h</b> &quot;&quot; prints a blank line, don't use <b>-h</b>&quot;&quot;</dd> 
<dt><b>-i[CHAR[WIDTH]], --output-tabs[=CHAR[WIDTH]]</b></dt> 
<dd>replace spaces with CHARs (TABs) to tab WIDTH (8)</dd> 
<dt><b>-J, --join-lines</b></dt> 
<dd>merge full lines, turns off <b>-W</b> line truncation, no column alignment, <b>--sep-string</b>[=<i>STRING</i>] sets separators</dd> 
<dt><b>-l, --length=PAGE_LENGTH</b></dt> 
<dd>set the page length to PAGE_LENGTH (66) lines (default number of lines of text 56, and with <b>-F</b> 63). implies <b>-t</b> if PAGE_LENGTH &lt;= 10</dd> 
<dt><b>-m, --merge</b></dt> 
<dd>print all files in parallel, one in each column, truncate lines, but join lines of full length with <b>-J</b></dd> 
<dt><b>-n[SEP[DIGITS]], --number-lines[=SEP[DIGITS]]</b></dt> 
<dd>number lines, use DIGITS (5) digits, then SEP (TAB), default counting starts with 1st line of input file</dd> 
<dt><b>-N, --first-line-number=NUMBER</b></dt> 
<dd>start counting with NUMBER at 1st line of first page printed (see +FIRST_PAGE)</dd> 
<dt><b>-o, --indent=MARGIN</b></dt> 
<dd>offset each line with MARGIN (zero) spaces, do not affect <b>-w</b> or <b>-W</b>, MARGIN will be added to PAGE_WIDTH</dd> 
<dt><b>-r, --no-file-warnings</b></dt> 
<dd>omit warning when a file cannot be opened</dd> 
<dt><b>-s[CHAR], --separator[=CHAR]</b></dt> 
<dd>separate columns by a single character, default for CHAR is the &lt;TAB&gt; character without <b>-w</b> and 'no char' with <b>-w</b>. <b>-s</b>[<i>CHAR</i>] turns off line truncation of all 3 column options (<b>-COLUMN</b>|-a <b>-COLUMN</b>|-m) except <b>-w</b> is set</dd> 
<dt><b>-S[STRING], --sep-string[=STRING]</b></dt> 
<dd>separate columns by STRING, without <b>-S</b>: Default separator &lt;TAB&gt; with <b>-J</b> and &lt;space&gt; otherwise (same as <b>-S</b>&quot; &quot;), no effect on column options</dd> 
<dt><b>-t, --omit-header</b></dt> 
<dd>omit page headers and trailers; implied if PAGE_LENGTH &lt;= 10</dd> 
<dt><b>-T, --omit-pagination</b></dt> 
<dd>omit page headers and trailers, eliminate any pagination by form feeds set in input files</dd> 
<dt><b>-v, --show-nonprinting</b></dt> 
<dd>use octal backslash notation</dd> 
<dt><b>-w, --width=PAGE_WIDTH</b></dt> 
<dd>set page width to PAGE_WIDTH (72) characters for multiple text-column output only, <b>-s</b>[<i>char</i>] turns off (72)</dd> 
<dt><b>-W, --page-width=PAGE_WIDTH</b></dt> 
<dd>set page width to PAGE_WIDTH (72) characters always, truncate lines, except <b>-J</b> option is set, no interference with <b>-S</b> or <b>-s</b></dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Pete TerMaat and Roland Huebner.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/pr&gt; <br/> or available locally via: info '(coreutils) pr invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
