---
title: "ugrep(1)"
name: "ugrep"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ugrep/"
description: "ugrep, ug – file pattern searcher"
---

<p><b>ugrep</b>, <b>ug</b> -- file pattern searcher</p> <h2>SYNOPSIS</h2>
<pre><code>ugrep [OPTIONS] [-i|-j] [-Q|PATTERN] [-e PATTERN] [-N PATTERN] [-f FILE]
[-E|-F|-G|-P|-Z] [-U] [-m [MIN,][MAX]] [--bool [--files|--lines]]
[-r|-R|-1|...|-9|-10|-11|...] [-t TYPES] [-g GLOBS] [--sort[=KEY]]
[-q|-l|-c|-o] [-v] [-n] [-k] [-b] [-A NUM] [-B NUM] [-C NUM] [-y]
[--color[=WHEN]|--colour[=WHEN]] [--pretty] [--pager[=COMMAND]]
[--hexdump|--csv|--json|--xml] [-I] [-z] [--zmax=NUM] [FILE ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ugrep</b> utility searches any given input files, selecting files and lines that match one or more patterns specified as regular expressions or as fixed strings. A pattern matches multiple input lines when the pattern's regular expression matches one or more newlines. An empty pattern matches every line. Each input line that matches at least one of the patterns is written to the standard output.</p>
<p>The <b>ug</b> command is intended for interactive searching, using a `.ugrep' configuration file located in the working directory or, if not found, in the home directory, see CONFIGURATION. <b>ug</b> is equivalent to <b>ugrep --config</b> <b>--pretty --sort</b> to load a configuration file, enhance the terminal output, and to sort files by name.</p>
<p>The <b>ugrep+</b> and <b>ug+</b> commands are the same as the <b>ugrep</b> and <b>ug</b> commands, but also use filters to search pdfs, documents, e-books, and image metadata, when the corresponding filter tools are installed.</p>
<p>A list of matching files is produced with option <b>-l</b> (<b>--files-with-matches</b>). Option <b>-c</b> (<b>--count</b>) counts the number of matching lines. When combined with option <b>-o</b>, counts the total number of matches. When combined with option <b>-m1,</b> (<b>--min-count=1</b>), skips files with zero matches.</p>
<p>The default pattern syntax is an extended form of the POSIX ERE syntax, same as option <b>-E</b> (<b>--extended-regexp</b>). Try <b>ug --help regex</b> for help with pattern syntax and how to use logical connectives to specify Boolean search queries with option <b>-%</b> (<b>--bool</b>) to match lines and <b>-%%</b> (<b>--bool --files</b>) to match files. Options <b>-F</b> (<b>--fixed-strings</b>), <b>-G</b> (<b>--basic-regexp</b>) and <b>-P</b> (<b>--perl-regexp</b>) specify other pattern syntaxes.</p>
<p>Option <b>-i</b> (<b>--ignore-case</b>) ignores letter case in patterns. Option <b>-j</b> (<b>--smart-case</b>) enables <b>-i</b> only if the search patterns are specified in lower case.</p>
<p>Fuzzy (approximate) search is specified with option <b>-Z</b> (<b>--fuzzy</b>) with an optional argument to control character insertions, deletions, and/or substitutions. Try <b>ug --help fuzzy</b> for help with fuzzy search.</p>
<p>Note that pattern `.' matches any non-newline character. Pattern `\n' matches a newline character. Multiple lines may be matched with patterns that match one or more newline characters.</p>
<p>The empty pattern &quot;&quot; matches all lines. Other empty-matching patterns do not. For example, the pattern `a*' will match one or more a's. Option <b>-Y</b> forces empty matches for compatibility with other grep tools.</p>
<p>Option <b>-f</b> <i>FILE</i> matches patterns specified in <i>FILE</i>.</p>
<p>By default Unicode patterns are matched. Option <b>-U</b> (<b>--ascii</b> or <b>--binary</b>) disables Unicode matching for ASCII and binary pattern matching. Non-Unicode matching is more efficient.</p>
<p><b>ugrep</b> accepts input of various encoding formats and normalizes the output to UTF-8. When a UTF byte order mark is present in the input, the input is automatically normalized. An input encoding format may be specified with option <b>--encoding</b>.</p>
<p>If no <i>FILE</i> arguments are specified and standard input is read from a terminal, recursive searches are performed as if <b>-r</b> is specified. To force reading from standard input, specify `-' as a <i>FILE</i> argument.</p>
<p>Directories specified as <i>FILE</i> arguments are searched without recursing deeper into subdirectories, unless <b>-R</b>, <b>-r</b>, or <b>-2</b>...<b>-9</b> is specified to search subdirectories recursively (up to the specified depth.)</p>
<p>Option <b>-I</b> (<b>--ignore-binary</b>) ignores binary files. A binary file is a file with non-text content. A file with zero bytes or invalid UTF formatting is considered binary.</p>
<p>Hidden files and directories are ignored in recursive searches. Option <b>-.</b> (<b>--hidden</b>) includes hidden files and directories in recursive searches.</p>
<p>To match the names of files to search and the names of directories to recurse, one or more of the following options may be specified. Option <b>-O</b> specifies one or more filename extensions to match. Option <b>-t</b> specifies one or more file types to search (<b>-t list</b> outputs a list of types.) Option <b>-g</b> specifies a gitignore-style glob pattern to match filenames. Option <b>--ignore-files</b> specifies a file with gitignore-style globs to ignore directories and files. Try <b>ug --help globs</b> for help with filename and directory name matching. See also section GLOBBING.</p>
<p>Compressed files and archives are searched with option <b>-z</b> (<b>--decompress</b>). When used with option <b>--zmax</b>=<i>NUM</i>, searches the contents of compressed files and archives stored within archives up to <i>NUM</i> levels.</p>
<p>Output to a terminal for viewing is enhanced with <b>--pretty</b>, which is enabled by default with the <b>ug</b> command.</p>
<p>A query terminal user interface (TUI) is opened with <b>-Q</b> (<b>--query</b>) to interactively specify search patterns and view search results. A <i>PATTERN</i> argument requires <b>-e PATTERN</b> to start the query TUI with the specified pattern.</p>
<p>A terminal output pager is enabled with <b>--pager</b> that accepts an optional <i>COMMAND</i> to view the output.</p>
<p>Customized output is produced with option <b>--format</b> or <b>--replace</b>. Try <b>ug --help format</b> for help with custom formatting of the output. See also section FORMAT. Predefined formats include CSV with option <b>--csv</b>, JSON with option <b>--json</b>, and XML with option <b>--xml</b>. Hexdumps are output with option <b>-X</b> (<b>--hex</b>) or with option <b>--hexdump</b> to customize hexdumps.</p>
<p>A `--' signals the end of options; the rest of the parameters are <i>FILE</i> arguments, allowing filenames to begin with a `-' character.</p>
<p>Long options may start with `--no-' to disable, when applicable.</p>
<p><b>ug --help </b><i>WHAT</i> displays help on options related to <i>WHAT</i>.</p>
<p>The following options are available:</p>
<dl> 
<dt><b>-A</b> <i>NUM</i>, <b>--after-context</b>=<i>NUM</i></dt> 
<dd>Output NUM lines of trailing context after matching lines. Places a <b>--group-separator</b> between contiguous groups of matches. If <b>-o</b> is specified, output the match with context to fit NUM columns after the match or shortens the match. See also options <b>-B</b>, <b>-C</b> and <b>-y</b>.</dd> 
<dt><b>-a</b>, <b>--text</b></dt> 
<dd>Process a binary file as if it were text. This is equivalent to the <b>--binary-files</b>=text option. This option might output binary garbage to the terminal, which can have problematic consequences if the terminal driver interprets some of it as terminal commands.</dd> 
<dt><b>--all</b>, -@</dt> 
<dd>Search all files except hidden: cancel previous file and directory search restrictions and cancel <b>--ignore-binary</b> and <b>--ignore-files</b> when specified. Restrictions specified after this option, i.e. to the right, are still applied. For example, -@I searches all non-binary files and -@. searches all files including hidden files. Note that hidden files and directories are never searched, unless option <b>-.</b> or <b>--hidden</b> is specified.</dd> 
<dt><b>--and</b> [<b>-e</b>] PATTERN</dt> 
<dd>Specify additional PATTERN that must match. Additional <b>-e</b> <i>PATTERN</i> following this option is considered an alternative pattern to match, i.e. each <b>-e</b> is interpreted as an OR pattern enclosed within the AND. For example, <b>-e</b> <i>A</i> <b>-e</b> <i>B</i> <b>--and</b> <b>-e</b> <i>C</i> <b>-e</b> <i>D</i> matches lines with (`A' or `B') and (`C' or `D'). Note that multiple <b>-e</b> <i>PATTERN</i> are alternations that bind more tightly together than <b>--and</b>. Option <b>--stats</b> displays the search patterns applied. See also options <b>--not</b>, <b>--andnot</b>, <b>--bool</b>, <b>--files</b> and <b>--lines</b>.</dd> 
<dt><b>--andnot</b> [<b>-e</b>] PATTERN</dt> 
<dd>Combines <b>--and</b> <b>--not</b>. See also options <b>--and</b>, <b>--not</b> and <b>--bool</b>.</dd> 
<dt><b>-B</b> <i>NUM</i>, <b>--before-context</b>=<i>NUM</i></dt> 
<dd>Output NUM lines of leading context before matching lines. Places a <b>--group-separator</b> between contiguous groups of matches. If <b>-o</b> is specified, output the match with context to fit NUM columns before the match or shortens the match. See also options <b>-A</b>, <b>-C</b> and <b>-y</b>.</dd> 
<dt><b>-b</b>, <b>--byte-offset</b></dt> 
<dd>The offset in bytes of a pattern match is displayed in front of the respective matched line. When <b>-u</b> or <b>--ungroup</b> is specified, displays the offset for each pattern matched on the same line. Byte offsets are exact for ASCII, UTF-8 and raw binary input. Otherwise, the offset in the UTF-8-normalized input is displayed.</dd> 
<dt><b>--binary-files</b>=<i>TYPE</i></dt> 
<dd>Controls searching and reporting pattern matches in binary files. TYPE can be `binary', `without-match`, `text`, `hex` and `with-hex'. The default is `binary' to search binary files and to report a match without displaying the match. `without-match' ignores binary matches. `text' treats all binary files as text, which might output binary garbage to the terminal, which can have problematic consequences if the terminal driver interprets some of it as commands. `hex' reports all matches in hexadecimal. `with-hex' only reports binary matches in hexadecimal, leaving text matches alone. Files having NUL (zero) bytes are binary and files with invalid UTF encoding are binary unless option <b>-U</b> or <b>--ascii</b> or <b>--binary</b> is specified. Short options are <b>-a</b>, <b>-I</b>, <b>-W</b>, <b>-X</b>.</dd> 
<dt><b>--bool</b>, <b>-%</b>, <b>-%</b>%</dt> 
<dd>Specifies Boolean query patterns. A Boolean query pattern is composed of `AND', `OR', `NOT' operators and grouping with `(' `)'. Spacing between subpatterns is the same as `AND', `|' is the same as `OR' and a `-' is the same as `NOT'. The `OR' operator binds more tightly than `AND'. For example, <b>--bool</b> 'A|B C|D' matches lines with (`A' or `B') and (`C' or `D'), <b>--bool</b> 'A <b>-B</b>' matches lines with `A' and not `B'. Operators `AND', `OR', `NOT' require proper spacing. For example, <b>--bool</b> 'A OR B AND C OR D' matches lines with (`A' or `B') and (`C' or `D'), <b>--bool</b> 'A AND NOT B' matches lines with `A' without `B'. Quoted subpatterns are matched literally as strings. For example, <b>--bool</b> 'A &quot;AND&quot;|&quot;OR&quot;' matches lines with `A' and also either `AND' or `OR'. Parentheses are used for grouping. For example, <b>--bool</b> '(A B)|C' matches lines with `A' and `B', or lines with `C'. Note that all subpatterns in a Boolean query pattern are regular expressions, unless <b>-F</b> is specified. Options <b>-E</b>, <b>-F</b>, <b>-G</b>, <b>-P</b> and <b>-Z</b> can be combined with <b>--bool</b> to match subpatterns as strings or regular expressions (<b>-E</b> is the default.) This option does not apply to <b>-f</b> <i>FILE</i> patterns. The double short option <b>-%</b>% enables options <b>--bool</b> <b>--files</b>. Option <b>--stats</b> displays the Boolean search patterns applied. See also options <b>--and</b>, <b>--andnot</b>, <b>--not</b>, <b>--files</b> and <b>--lines</b>.</dd> 
<dt><b>--break</b></dt> 
<dd>Adds a line break between results from different files. This option is enabled by <b>--heading</b>.</dd> 
<dt><b>-C</b> <i>NUM</i>, <b>--context</b>=<i>NUM</i></dt> 
<dd>Output NUM lines of leading and trailing context surrounding each matching line. Places a <b>--group-separator</b> between contiguous groups of matches. If <b>-o</b> is specified, output the match with context to fit NUM columns before and after the match or shortens the match. See also options <b>-A</b>, <b>-B</b> and <b>-y</b>.</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Only a count of selected lines is written to standard output. When <b>-o</b> or <b>-u</b> is specified, counts the number of patterns matched. When <b>-v</b> is specified, counts the number of non-matching lines. When <b>-m</b>1, (with a comma or <b>--min-count</b>=1) is specified, counts only matching files without outputting zero matches.</dd> 
<dt><b>--color</b>[=<i>WHEN</i>], <b>--colour</b>[=<i>WHEN</i>]</dt> 
<dd>Mark up the matching text with the colors specified with option <b>--colors</b> or the GREP_COLOR or GREP_COLORS environment variable. WHEN can be `never', `always', or `auto', where `auto' marks up matches only when output on a terminal. The default is `auto'.</dd> 
<dt><b>--colors</b>=<i>COLORS</i>, <b>--colours</b>=<i>COLORS</i></dt> 
<dd>Use COLORS to mark up text. COLORS is a colon-separated list of one or more parameters `sl=' (selected line), `cx=' (context line), `mt=' (matched text), `ms=' (match selected), `mc=' (match context), `fn=' (file name), `ln=' (line number), `cn=' (column number), `bn=' (byte offset), `se=' (separator), `qp=' (TUI prompt), `qe=' (TUI errors), `qr=' (TUI regex), `qm=' (TUI regex meta characters), `ql=' (TUI regex lists and literals), `qb=' (TUI regex braces). Parameter values are ANSI SGR color codes or `k' (black), `r' (red), `g' (green), `y' (yellow), `b' (blue), `m' (magenta), `c' (cyan), `w' (white), or leave empty for no color. Upper case specifies background colors. A `+' qualifies a color as bright. A foreground and a background color may be combined with font properties `n' (normal), `f' (faint), `h' (highlight), `i' (invert), `u' (underline). Parameter `hl' enables file name hyperlinks. Parameter `rv' reverses the `sl=' and `cx=' parameters when option <b>-v</b> is specified. Selectively overrides GREP_COLORS. Legacy grep single parameter codes may be specified, for example <b>--colors</b>='7;32' or <b>--colors</b>=ig to set ms (match selected).</dd> 
<dt><b>--config</b>[=<i>FILE</i>], <b>---</b>[<i>FILE</i>]</dt> 
<dd>Use configuration FILE. The default FILE is `.ugrep'. The working directory is checked first for FILE, then the home directory. The options specified in the configuration FILE are parsed first, followed by the remaining options specified on the command line. The ug command automatically loads a `.ugrep' configuration file when present, unless <b>--config</b>=<i>FILE</i> or <b>--no-config</b> is specified.</dd> 
<dt><b>--no-config</b></dt> 
<dd>Do not automatically load the default .ugrep configuration file.</dd> 
<dt><b>--no-confirm</b></dt> 
<dd>Do not confirm actions in <b>-Q</b> query TUI. The default is confirm.</dd> 
<dt><b>--cpp</b></dt> 
<dd>Output file matches in C++. See also options <b>--format</b> and <b>-u</b>.</dd> 
<dt><b>--csv</b></dt> 
<dd>Output file matches in CSV. When <b>-H</b>, <b>-n</b>, <b>-k</b>, or <b>-b</b> is specified, additional values are output. See also options <b>--format</b> and <b>-u</b>.</dd> 
<dt><b>-D</b> <i>ACTION</i>, <b>--devices</b>=<i>ACTION</i></dt> 
<dd>If an input file is a device, FIFO or socket, use ACTION to process it. When ACTION is `skip', devices are ignored. When ACTION is `read', devices are read just as if they were ordinary files. The default ACTION is `skip', except for devices specified as arguments on the command line, which can be explicitly skipped with <b>-D</b>skip.</dd> 
<dt><b>-d</b> <i>ACTION</i>, <b>--directories</b>=<i>ACTION</i></dt> 
<dd>If an input file is a directory, use ACTION to process it. When ACTION is `read', warn when directories are read as input. When ACTION is `recurse', read all files under each directory, recursively, following symbolic links only if they are on the command line. This is equivalent to the <b>-r</b> option. When ACTION is `dereference-recurse', read all files under each directory, recursively, following symbolic links. This is equivalent to the <b>-R</b> option. When no files or directories are specified on the command line, ACTION defaults to `recurse` or option <b>-r</b>.</dd> 
<dt><b>--delay</b>=<i>DELAY</i></dt> 
<dd>Set the default <b>-Q</b> key response delay. Default is 3 for 300ms.</dd> 
<dt><b>--depth</b>=[<i>MIN</i>,][<i>MAX</i>], <b>-1</b>, <b>-2</b>, <b>-3</b>, ... <b>-9</b>, <b>-1</b>0, <b>-1</b>1, ...</dt> 
<dd>Restrict recursive searches from MIN to MAX directory levels deep, where <b>-1</b> (<b>--depth</b>=1) searches the specified path without recursing into subdirectories. The short forms <b>-3</b> <b>-5</b>, <b>-3</b>-5 and <b>-3</b>,5 search 3 to 5 levels deep. Enables <b>-r</b> if <b>-R</b> or <b>-r</b> is not specified.</dd> 
<dt><b>--dotall</b></dt> 
<dd>Dot `.' in regular expressions matches anything, including newline. Note that `.*' matches all input and should not be used.</dd> 
<dt><b>-E</b>, <b>--extended-regexp</b></dt> 
<dd>Interpret patterns as extended regular expressions (EREs). This is the default.</dd> 
<dt><b>-e</b> <i>PATTERN</i>, <b>--regexp</b>=<i>PATTERN</i></dt> 
<dd>Specify a PATTERN to search the input. An input line is selected if it matches any of the specified patterns. This option is useful when multiple <b>-e</b> options are used to specify multiple patterns, or when a pattern starts with a dash (`-'), or to specify a pattern after option <b>-f</b> or after the FILE arguments.</dd> 
<dt><b>--encoding</b>=<i>ENCODING</i></dt> 
<dd>The encoding format of the input. The default ENCODING is binary or UTF-8 which are treated the same. Therefore, <b>--encoding</b>=binary has no effect. Contrast this with option <b>-U</b> or <b>--ascii</b> or <b>--binary</b> that specifies raw binary PATTERN matching. ENCODING can be: `binary', `ASCII', `UTF-8', `UTF-16', `UTF-16BE', `UTF-16LE', `UTF-32', `UTF-32BE', `UTF-32LE', `LATIN1', `ISO-8859-1', `ISO-8859-2', `ISO-8859-3', `ISO-8859-4', `ISO-8859-5', `ISO-8859-6', `ISO-8859-7', `ISO-8859-8', `ISO-8859-9', `ISO-8859-10', `ISO-8859-11', `ISO-8859-13', `ISO-8859-14', `ISO-8859-15', `ISO-8859-16', `MAC', `MACROMAN', `EBCDIC', `CP437', `CP850', `CP858', `CP1250', `CP1251', `CP1252', `CP1253', `CP1254', `CP1255', `CP1256', `CP1257', `CP1258', `KOI8-R', `KOI8-U', `KOI8-RU', `null-data'.</dd> 
<dt><b>--exclude</b>=<i>GLOB</i></dt> 
<dd>Exclude files whose name matches GLOB, same as <b>-g</b> ^GLOB. GLOB can use **, *, ?, and [...] as wildcards and \ to quote a wildcard or backslash character literally. When GLOB contains a `/', full pathnames are matched. Otherwise basenames are matched. When GLOB ends with a `/', directories are excluded as if <b>--exclude-dir</b> is specified. Otherwise files are excluded. Note that <b>--exclude</b> patterns take priority over <b>--include</b> patterns. GLOB should be quoted to prevent shell globbing. This option may be repeated.</dd> 
<dt><b>--exclude-dir</b>=<i>GLOB</i></dt> 
<dd>Exclude directories whose name matches GLOB from recursive searches, same as <b>-g</b> ^GLOB/. GLOB may use **, *, ?, and [...] as wildcards and \ to quote a wildcard or backslash character literally. When GLOB contains a `/', full pathnames are matched. Otherwise basenames are matched. Note that <b>--exclude-dir</b> patterns take priority over <b>--include-dir</b> patterns. GLOB should be quoted to prevent shell globbing. This option may be repeated.</dd> 
<dt><b>--exclude-from</b>=<i>FILE</i></dt> 
<dd>Read the globs from FILE and skip files and directories whose name matches one or more globs. A glob may use **, *, ?, and [...] as wildcards and \ to quote a wildcard or backslash character literally. When a glob contains a `/', full pathnames are matched. Otherwise basenames are matched. When a glob ends with a `/', directories are excluded as if <b>--exclude-dir</b> is specified. Otherwise files are excluded. A glob starting with a `!' overrides previously-specified exclusions by including matching files. Lines starting with a `#' in FILE are ignored. When FILE is a `-', standard input is read. This option may be repeated. See also related option <b>--ignore-files</b> for subdirectory-specific exclusions.</dd> 
<dt><b>--exclude-fs</b>=<i>MOUNTS</i></dt> 
<dd>Exclude file systems specified by MOUNTS from recursive searches. MOUNTS is a comma-separated list of mount points or pathnames to directories. When MOUNTS is not specified, only descends into the file systems associated with the specified file and directory search targets, i.e. excludes all other file systems. Note that <b>--exclude-fs</b>=<i>MOUNTS</i> take priority over <b>--include-fs</b>=<i>MOUNTS</i>. This option may be repeated.</dd> 
<dt><b>-F</b>, <b>--fixed-strings</b></dt> 
<dd>Interpret pattern as a set of fixed strings, separated by newlines, any of which is to be matched. This makes ugrep behave as fgrep. If a PATTERN is specified, or <b>-e</b> <i>PATTERN</i> or <b>-N</b> <i>PATTERN</i>, then this option has no effect on <b>-f</b> <i>FILE</i> patterns to allow <b>-f</b> <i>FILE</i> patterns to narrow or widen the scope of the PATTERN search.</dd> 
<dt><b>-f</b> <i>FILE</i>, <b>--file</b>=<i>FILE</i></dt> 
<dd>Read newline-separated patterns from FILE. White space in patterns is significant. Empty lines in FILE are ignored. If FILE does not exist, the GREP_PATH environment variable is used as path to FILE. If that fails, looks for FILE in /usr/local/share/ugrep/patterns. When FILE is a `-', standard input is read. Empty files contain no patterns; thus nothing is matched. This option may be repeated.</dd> 
<dt><b>--files</b>, <b>-%</b>%</dt> 
<dd>Boolean file matching mode, the opposite of <b>--lines</b>. When combined with option <b>--bool</b>, matches a file if all Boolean conditions are satisfied. For example, <b>--bool</b> <b>--files</b> 'A B|C <b>-D</b>' matches a file if some lines match `A', and some lines match either `B' or `C', and no line matches `D'. See also options <b>--and</b>, <b>--andnot</b>, <b>--not</b>, <b>--bool</b> and <b>--lines</b>. The double short option <b>-%</b>% enables options <b>--bool</b> <b>--files</b>.</dd> 
<dt><b>--filter</b>=<i>COMMANDS</i></dt> 
<dd>Filter files through the specified COMMANDS first before searching. COMMANDS is a comma-separated list of `exts:command arguments', where `exts' is a comma-separated list of filename extensions and `command' is a filter utility. Files matching one of `exts' are filtered. A `*' matches any file. The specified `command' may include arguments separated by spaces. An argument may be quoted to include spacing, commas or a `%'. A `%' argument expands into the pathname to search. For example, <b>--filter</b>='pdf:pdftotext % -' searches PDF files. The `%' expands into a `-' when searching standard input. When a `%' is not specified, the filter command should read from standard input and write to standard output. Option <b>--label</b>=.ext may be used to specify extension `ext' when searching standard input. Note that `exts` filename extension matching is case insensitive. This option may be repeated.</dd> 
<dt><b>--filter-magic-label</b>=[+]LABEL:MAGIC</dt> 
<dd>Associate LABEL with files whose signature &quot;magic bytes&quot; match the MAGIC regex pattern. Only files that have no filename extension are labeled, unless +LABEL is specified. When LABEL matches an extension specified in <b>--filter</b>=<i>COMMANDS</i>, the corresponding command is invoked. This option may be repeated.</dd> 
<dt><b>--format</b>=<i>FORMAT</i></dt> 
<dd>Output FORMAT-formatted matches. For example <b>--format</b>='%f:%n:%O%~' outputs matching lines `%O' with filename `%f` and line number `%n' followed by a newline `%~'. If <b>-P</b> is specified, FORMAT may include `%1' to `%9', `%[<i>NUM</i>]#' and `%[<i>NAME</i>]#' to output group captures. A `%%' outputs `%'. See `ugrep <b>--help</b> format' and `man ugrep' section FORMAT for details. When option <b>-o</b> is specified, option <b>-u</b> is also enabled. Context options <b>-A</b>, <b>-B</b>, <b>-C</b> and <b>-y</b> are ignored.</dd> 
<dt><b>--free-space</b></dt> 
<dd>Spacing (blanks and tabs) in regular expressions are ignored.</dd> 
<dt><b>--from</b>=<i>FILE</i></dt> 
<dd>Read additional pathnames of files to search from FILE. When FILE is a `-', standard input is read. This option is useful with `find</dd> 
<dt><b>-G</b>, <b>--basic-regexp</b></dt> 
<dd>Interpret patterns as basic regular expressions (BREs).</dd> 
<dt><b>-g</b> <i>GLOBS</i>, <b>--glob</b>=<i>GLOBS</i>, <b>--iglob</b>=<i>GLOBS</i></dt> 
<dd>Only search files whose name matches the specified comma-separated list of GLOBS, same as <b>--include</b>='glob' for each `glob' in GLOBS. When a `glob' is preceded by a `!' or a `^', skip files whose name matches `glob', same as <b>--exclude</b>='glob'. When `glob' contains a `/', full pathnames are matched and option <b>-r</b> is enabled to recurse into directories if <b>-d</b>, <b>-r</b> or <b>-R</b> is not already specified. Otherwise basenames are matched. When `glob' ends with a `/', directories are matched, same as <b>--include-dir</b>='glob' and <b>--exclude-dir</b>='glob'. A leading `./' or just `/' matches the working directory. Option <b>--iglob</b>=<i>GLOBS</i> performs case-insensitive name matching. This option may be repeated and may be combined with options <b>-M</b>, <b>-O</b> and <b>-t</b>. For more details, see `ugrep <b>--help</b> globs' and `man ugrep' section GLOBBING for details.</dd> 
<dt><b>--glob-ignore-case</b></dt> 
<dd>Perform case-insensitive glob matching in general.</dd> 
<dt><b>--group-separator</b>[=<i>SEP</i>]</dt> 
<dd>Use SEP as a group separator for context options <b>-A</b>, <b>-B</b> and <b>-C</b>. The default is a double hyphen (`<b>--</b>').</dd> 
<dt><b>--no-group-separator</b></dt> 
<dd>Removes the group separator line from the output for context options <b>-A</b>, <b>-B</b> and <b>-C</b>.</dd> 
<dt><b>-H</b>, <b>--with-filename</b></dt> 
<dd>Always print the filename with output lines. This is the default when there is more than one file to search.</dd> 
<dt><b>-h</b>, <b>--no-filename</b></dt> 
<dd>Never print filenames with output lines. This is the default when there is only one file (or only standard input) to search.</dd> 
<dt><b>--heading</b>, <b>-+</b></dt> 
<dd>Group matches per file. Adds a heading and a line break between results from different files. This option is enabled by <b>--pretty</b> when the output is sent to the terminal.</dd> 
<dt><b>--help</b> [<i>WHAT</i>], <b>-?</b> [<i>WHAT</i>]</dt> 
<dd>Display a help message on options related to WHAT when specified. In addition, `<b>--help</b> regex' displays an overview of regular expressions, `<b>--help</b> globs' displays an overview of glob syntax and conventions, `<b>--help</b> fuzzy' displays details of fuzzy search, and `<b>--help</b> format' displays a list of option <b>--format</b>=<i>FORMAT</i> fields.</dd> 
<dt><b>--hexdump</b>[=[1-8][a][bch][A[<i>NUM</i>]][B[<i>NUM</i>]][C[<i>NUM</i>]]]</dt> 
<dd>Output matches in 1 to 8 columns of 8 hexadecimal octets. The default is 2 columns or 16 octets per line. Argument `a' outputs a `*' for all hex lines that are identical to the previous hex line, `b' removes all space breaks, `c' removes the character column, `h' removes hex spacing, `A' includes up to NUM hex lines after a match, `B' includes up to NUM hex lines before a match and `C' includes up to NUM hex lines before and after a match. Arguments `A', `B' and `C' are the same as options <b>-A</b>, <b>-B</b> and <b>-C</b> when used with <b>--hexdump</b>. See also options <b>-U</b>, <b>-W</b> and <b>-X</b>.</dd> 
<dt><b>--hidden</b>, <b>-.</b></dt> 
<dd>Search hidden files and directories (enabled by default in grep compatibility mode).</dd> 
<dt><b>--hyperlink</b>[=[<i>PREFIX</i>][+]]</dt> 
<dd>Hyperlinks are enabled for file names when colors are enabled. Same as <b>--colors</b>=hl. When PREFIX is specified, replaces file:// with PREFIX:// in the hyperlink. A `+' includes the line number in the hyperlink and when option <b>-k</b> is specified, the column number.</dd> 
<dt><b>-I</b>, <b>--ignore-binary</b></dt> 
<dd>Ignore matches in binary files. This option is equivalent to the <b>--binary-files</b>=without-match option. Files having NUL (zero) bytes are binary. Also files with invalid UTF encoding are binary unless option <b>-U</b> or <b>--ascii</b> or <b>--binary</b> is specified.</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Perform case insensitive matching. By default, ugrep is case sensitive.</dd> 
<dt><b>--ignore-files</b>[=<i>FILE</i>]</dt> 
<dd>Ignore files and directories matching the globs in each FILE that is encountered in recursive searches. The default FILE is `.gitignore'. Matching files and directories located in the directory of the FILE and in subdirectories are ignored. When FILE is a full pathname, FILE is read ahead of the recursive search and globs are globally applied to ignore files and directories. When FILE is a `-', standard input is read. Globbing is the same as for <b>--exclude-from</b>=<i>FILE</i>, except that <b>--ignore-files</b> excludes files and also directories when globs match. This option may be repeated.</dd> 
<dt><b>--no-ignore-files</b></dt> 
<dd>Do not ignore files, i.e. cancel <b>--ignore-files</b> when specified.</dd> 
<dt><b>--include</b>=<i>GLOB</i></dt> 
<dd>Only search files whose name matches GLOB, same as <b>-g</b> <i>GLOB</i>. GLOB may use **, *, ?, and [...] as wildcards and \ to quote a wildcard or backslash character literally. When GLOB contains a `/', full pathnames are matched and option <b>-r</b> is enabled to recurse into directories if <b>-d</b>, <b>-r</b> or <b>-R</b> is not already specified. Otherwise basenames are matched. When GLOB ends with a `/', directories are included as if <b>--include-dir</b> is specified. Otherwise files are included. Note that <b>--exclude</b> patterns take priority over <b>--include</b> patterns. GLOB should be quoted to prevent shell globbing. This option may be repeated.</dd> 
<dt><b>--include-dir</b>=<i>GLOB</i></dt> 
<dd>Only directories whose name matches GLOB are included in recursive searches, same as <b>-g</b> <i>GLOB</i>/. GLOB may use **, *, ?, and [...] as wildcards and \ to quote a wildcard or backslash character literally. When GLOB contains a `/', full pathnames are matched and option <b>-r</b> is enabled to recurse into directories if <b>-d</b>, <b>-r</b> or <b>-R</b> is not already specified. Otherwise basenames are matched. Note that <b>--exclude-dir</b> patterns take priority over <b>--include-dir</b> patterns. GLOB should be quoted to prevent shell globbing. This option may be repeated.</dd> 
<dt><b>--include-from</b>=<i>FILE</i></dt> 
<dd>Read the globs from FILE and search only files and directories whose name matches one or more globs. A glob may use **, *, ?, and [...] as wildcards and \ to quote a wildcard or backslash character literally. When a glob contains a `/', full pathnames are matched. Otherwise basenames are matched. When a glob ends with a `/', directories are included as if <b>--include-dir</b> is specified. Otherwise files are included. A glob starting with a `!' overrides previously-specified inclusions by excluding matching files. Lines starting with a `#' and empty lines in FILE are ignored. When FILE is a `-', standard input is read. This option may be repeated.</dd> 
<dt><b>--include-fs</b>=<i>MOUNTS</i></dt> 
<dd>Only file systems specified by MOUNTS are included in recursive searches. MOUNTS is a comma-separated list of mount points or pathnames to directories. When MOUNTS is not specified, restricts recursive searches to the file system of the working directory, same as <b>--include-fs</b>=. (dot). Note that <b>--exclude-fs</b>=<i>MOUNTS</i> take priority over <b>--include-fs</b>=<i>MOUNTS</i>. This option may be repeated.</dd> 
<dt><b>--index</b></dt> 
<dd>Perform fast index-based recursive search. This option assumes, but does not require, that files are indexed with ugrep-indexer. This option also enables option <b>-r</b> or <b>--recursive</b>. Skips indexed non-matching files, archives and compressed files. Significant acceleration may be achieved on cold (not file-cached) and large file systems, or any file system that is slow to search. Note that the start-up time to search may be increased when complex search patterns are specified that contain large Unicode character classes combined with `*' or `+' repeats, which should be avoided. Option <b>-U</b> or <b>--ascii</b> or <b>--binary</b> improves performance. Option <b>--stats</b> displays an index search report.</dd> 
<dt><b>-J</b> <i>NUM</i>, <b>--jobs</b>=<i>NUM</i></dt> 
<dd>Specifies the number of threads spawned to search files. By default an optimum number of threads is spawned to search files simultaneously. <b>-J</b>1 disables threading: files are searched in the same order as specified.</dd> 
<dt><b>-j</b>, <b>--smart-case</b></dt> 
<dd>Perform case insensitive matching, unless a pattern is specified with a literal upper case letter.</dd> 
<dt><b>--json</b></dt> 
<dd>Output file matches in JSON. When <b>-H</b>, <b>-n</b>, <b>-k</b>, or <b>-b</b> is specified, additional values are output. See also options <b>--format</b> and <b>-u</b>.</dd> 
<dt><b>-K</b> [<i>MIN</i>,][<i>MAX</i>], <b>--range</b>=[<i>MIN</i>,][<i>MAX</i>], <b>--min-line</b>=<i>MIN</i>, <b>--max-line</b>=<i>MAX</i></dt> 
<dd>Start searching at line MIN, stop reading input after line MAX.</dd> 
<dt><b>-k</b>, <b>--column-number</b></dt> 
<dd>The column number of a pattern match is displayed in front of the respective matched line, starting at column 1. Tabs are expanded in counting columns, see also option <b>--tabs</b>.</dd> 
<dt><b>-L</b>, <b>--files-without-match</b></dt> 
<dd>Only the names of files not containing selected lines are written to standard output. Pathnames are listed once per file searched. If the standard input is searched, the string ``(standard input)'' is written.</dd> 
<dt><b>-l</b>, <b>--files-with-matches</b></dt> 
<dd>Only the names of files containing selected lines are written to standard output. Pathnames are listed once per file searched. If the standard input is searched, the string ``(standard input)'' is written. Stop reading input upon the first match.</dd> 
<dt><b>--label</b>=<i>LABEL</i></dt> 
<dd>Displays the LABEL value when input is read from standard input where a file name would normally be printed in the output. Associates a filename extension with standard input when LABEL has a suffix. The default value is `(standard input)'.</dd> 
<dt><b>--line-buffered</b></dt> 
<dd>Force output to be line buffered instead of block buffered.</dd> 
<dt><b>--lines</b></dt> 
<dd>Boolean line matching mode for option <b>--bool</b>, the default mode.</dd> 
<dt><b>-M</b> <i>MAGIC</i>, <b>--file-magic</b>=<i>MAGIC</i></dt> 
<dd>Only search files matching the magic signature pattern MAGIC. The signature &quot;magic bytes&quot; at the start of a file are compared to the MAGIC regex pattern. When matching, the file will be searched. When MAGIC is preceded by a `!' or a `^', skip files with matching MAGIC signatures. This option may be repeated and may be combined with options <b>-O</b> and <b>-t</b>. Every file on the search path is read, making recursive searches potentially more expensive.</dd> 
<dt><b>-m</b> [<i>MIN</i>,][<i>MAX</i>], <b>--min-count</b>=<i>MIN</i>, <b>--max-count</b>=<i>MAX</i></dt> 
<dd>Require MIN matches, stop reading input upon MAX matches. Output MIN to MAX matches. For example, <b>-m</b>1 outputs the first match and <b>-c</b>m1, (with a comma) counts nonzero matches. When <b>-u</b> or <b>--ungroup</b> is specified, each individual match counts. See also option <b>-K</b>.</dd> 
<dt><b>--match</b></dt> 
<dd>Match all lines. Same as specifying an empty pattern to search.</dd> 
<dt><b>--max-files</b>=<i>NUM</i></dt> 
<dd>Restrict the number of files matched to NUM. Note that <b>--sort</b> or <b>-J</b>1 may be specified to produce replicable results. If <b>--sort</b> is specified, then the number of threads spawned is limited to NUM.</dd> 
<dt><b>--max-size</b>=<i>MAX</i></dt> 
<dd>Only search files whose physical size does not exceed MAX bytes. Suffix MAX with kb, mb, gb, tb for kilo, mega, giga, or terabytes.</dd> 
<dt><b>--min-size</b>=<i>MIN</i></dt> 
<dd>Only search files whose physical size equals or exceeds MIN bytes. Suffix MIN with kb, mb, gb, tb for kilo, mega, giga, or terabytes.</dd> 
<dt><b>--mmap</b>[=<i>MAX</i>]</dt> 
<dd>Use memory maps to search files. By default, memory maps are used under certain conditions to improve performance. When MAX is specified, use up to MAX mmap memory per thread.</dd> 
<dt><b>-N</b> <i>PATTERN</i>, <b>--neg-regexp</b>=<i>PATTERN</i></dt> 
<dd>Specify a negative PATTERN to reject specific <b>-e</b> <i>PATTERN</i> matches with a counter pattern. Note that longer patterns take precedence over shorter patterns, i.e. a negative pattern must be of the same length or longer to reject matching patterns. Option <b>-N</b> cannot be specified with <b>-P</b>. This option may be repeated.</dd> 
<dt><b>-n</b>, <b>--line-number</b></dt> 
<dd>Each output line is preceded by its relative line number in the file, starting at line 1. The line number counter is reset for each file processed.</dd> 
<dt><b>--not</b> [<b>-e</b>] PATTERN</dt> 
<dd>Specifies that PATTERN should not match. Note that <b>-e</b> <i>A</i> <b>--not</b> <b>-e</b> <i>B</i> matches lines with `A' or lines without a `B'. To match lines with `A' that have no `B', specify <b>-e</b> <i>A</i> <b>--andnot</b> <b>-e</b> <i>B</i>. Option <b>--stats</b> displays the search patterns applied. See also options <b>--and</b>, <b>--andnot</b>, <b>--bool</b>, <b>--files</b> and <b>--lines</b>.</dd> 
<dt><b>--null</b>, <b>-0</b></dt> 
<dd>Output a zero byte after the file name. This option can be used with commands such as `find <b>-p</b>rint0' and `xargs <b>-0</b>' to process arbitrary file names, even those that contain newlines. See also options <b>-H</b> or <b>--with-filename</b> and <b>--null-data</b>.</dd> 
<dt><b>--null-data</b>, <b>-0</b>0</dt> 
<dd>Input and output are treated as sequences of lines with each line terminated by a zero byte instead of a newline; effectively swaps NUL with LF in the input and the output. When combined with option <b>--encoding</b>=<i>ENCODING</i>, output each line terminated by a zero byte without affecting the input specified as per ENCODING. Instead of option <b>--null-data</b>, option <b>--encoding</b>=null-data treats the input as a sequence of lines terminated by a zero byte without affecting the output. Option <b>--null-data</b> is not compatible with UTF-16/32 input. Since ugrep matches multiple lines when patterns are specified containing a newline `\n' or `\R', this option is not required for multi-line matching. See also options <b>--encoding</b> and <b>--null</b>.</dd> 
<dt><b>-O</b> <i>EXTENSIONS</i>, <b>--file-extension</b>=<i>EXTENSIONS</i></dt> 
<dd>Only search files whose filename extensions match the specified comma-separated list of EXTENSIONS, same as <b>-g</b> '*.ext' for each `ext' in EXTENSIONS. When an `ext' is preceded by a `!' or a `^', skip files whose filename extensions matches `ext', same as <b>-g</b> '^*.ext'. This option may be repeated and may be combined with options <b>-g</b>, <b>-M</b> and <b>-t</b>.</dd> 
<dt><b>-o</b>, <b>--only-matching</b></dt> 
<dd>Only the matching part of a pattern match is output. When <b>-A</b>, <b>-B</b> or <b>-C</b> is specified, fits the match and its context on a line within the specified number of columns.</dd> 
<dt><b>--only-line-number</b></dt> 
<dd>Only the line number of a matching line is output. The line number counter is reset for each file processed.</dd> 
<dt><b>-P</b>, <b>--perl-regexp</b></dt> 
<dd>Interpret PATTERN as a Perl regular expression using PCRE2. Note that Perl pattern matching differs from the default grep POSIX pattern matching.</dd> 
<dt><b>-p</b>, <b>--no-dereference</b></dt> 
<dd>If <b>-R</b> or <b>-r</b> is specified, do not follow symbolic links, even when symbolic links are specified on the command line.</dd> 
<dt><b>--pager</b>[=<i>COMMAND</i>]</dt> 
<dd>When output is sent to the terminal, uses COMMAND to page through the output. COMMAND defaults to environment variable PAGER when defined or `less'. Enables <b>--heading</b> and <b>--line-buffered</b>.</dd> 
<dt><b>--pretty</b>[=<i>WHEN</i>]</dt> 
<dd>When output is sent to the terminal, enables options <b>--color</b>, <b>--heading</b>, <b>-n</b>, <b>--sort</b>, <b>--tree</b> and <b>-T</b> when not explicitly disabled. WHEN can be `never', `always', or `auto'. The default is `auto'.</dd> 
<dt><b>-Q</b>[=<i>DELAY</i>], <b>--query</b>[=<i>DELAY</i>]</dt> 
<dd>Query mode: start a TUI to perform interactive searches. This mode requires an ANSI capable terminal. An optional DELAY argument may be specified to reduce or increase the response time to execute searches after the last key press, in increments of 100ms, where the default is 3 (300ms delay). No whitespace may be given between <b>-Q</b> and its argument DELAY. Initial patterns may be specified with <b>-e</b> <i>PATTERN</i>, i.e. a PATTERN argument requires option <b>-e</b>. Press F1 or CTRL-Z to view the help screen. Press F2 or CTRL-Y to invoke a command to view or edit the file shown at the top of the screen. This command can be specified with option <b>--view</b> and defaults to environment variable PAGER when defined, or VISUAL or EDITOR. Press TAB or SHIFT-TAB to navigate directories and to select a file to search. Press ENTER to select lines to output. Press ALT-l for option <b>-l</b> to list files, ALT-n for <b>-n</b>, etc. Non-option commands include ALT-] to increase context and ALT-} to increase fuzzyness. If ALT or OPTION keys are not available, then press CTRL-O + KEY to switch option `KEY', or press F1 or CTRL-Z for help and press KEY. See also options <b>--no-confirm</b>, <b>--delay</b>, <b>--split</b> and <b>--view</b>.</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>Quiet mode: suppress all output. Only search a file until a match has been found.</dd> 
<dt><b>-R</b>, <b>--dereference-recursive</b></dt> 
<dd>Recursively read all files under each directory, following symbolic links to files and directories, unlike <b>-r</b>.</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Recursively read all files under each directory, following symbolic links only if they are on the command line. Note that when no FILE arguments are specified and input is read from a terminal, recursive searches are performed as if <b>-r</b> is specified.</dd> 
<dt><b>--replace</b>=<i>FORMAT</i></dt> 
<dd>Replace matching patterns in the output by FORMAT with `%' fields. If <b>-P</b> is specified, FORMAT may include `%1' to `%9', `%[<i>NUM</i>]#' and `%[<i>NAME</i>]#' to output group captures. A `%%' outputs `%' and `%~' outputs a newline. See also option <b>--format</b>, `ugrep <b>--help</b> format' and `man ugrep' section FORMAT for details.</dd> 
<dt><b>-S</b>, <b>--dereference-files</b></dt> 
<dd>When <b>-r</b> is specified, follow symbolic links to files, but not to directories. The default is not to follow symbolic links.</dd> 
<dt><b>-s</b>, <b>--no-messages</b></dt> 
<dd>Silent mode: nonexistent and unreadable files are ignored and their error messages and warnings are suppressed.</dd> 
<dt><b>--save-config</b>[=<i>FILE</i>] [<i>OPTIONS</i>]</dt> 
<dd>Save configuration FILE to include OPTIONS. Update FILE when first loaded with <b>--config</b>=<i>FILE</i>. The default FILE is `.ugrep', which is automatically loaded by the ug command. When FILE is a `-', writes the configuration to standard output. Only part of the OPTIONS are saved that do not cause searches to fail when combined with other options. Additional options may be specified by editing the saved configuration file. A configuration file may be modified by adding one or more config=<i>FILE</i> to include configuration files, but recursive configuration file inclusion is not permitted.</dd> 
<dt><b>--separator</b>[=<i>SEP</i>], <b>--context-separator</b>=<i>SEP</i></dt> 
<dd>Use SEP as field separator between file name, line number, column number, byte offset and the matched line. The default separator is a colon (`:') and a bar (`|') for multi-line pattern matches, and a dash (`-') for context lines. See also option <b>--group-separator</b>.</dd> 
<dt><b>--split</b></dt> 
<dd>Split the <b>-Q</b> query TUI screen on startup.</dd> 
<dt><b>--sort</b>[=<i>KEY</i>]</dt> 
<dd>Displays matching files in the order specified by KEY in recursive searches. Normally the ug command sorts by name whereas the ugrep batch command displays matches in no particular order to improve performance. The sort KEY can be `name' to sort by pathname (default), `best' to sort by best match with option <b>-Z</b> (sort by best match requires two passes over files, which is expensive), `size' to sort by file size, `used' to sort by last access time, `changed' to sort by last modification time and `created' to sort by creation time. Sorting is reversed with `rname', `rbest', `rsize', `rused', `rchanged', or `rcreated'. Archive contents are not sorted. Subdirectories are sorted and displayed after matching files. FILE arguments are searched in the same order as specified.</dd> 
<dt><b>--stats</b></dt> 
<dd>Output statistics on the number of files and directories searched and the inclusion and exclusion constraints applied.</dd> 
<dt><b>-T</b>, <b>--initial-tab</b></dt> 
<dd>Add a tab space to separate the file name, line number, column number and byte offset with the matched line.</dd> 
<dt><b>-t</b> <i>TYPES</i>, <b>--file-type</b>=<i>TYPES</i></dt> 
<dd>Search only files associated with TYPES, a comma-separated list of file types. Each file type corresponds to a set of filename extensions passed to option <b>-O</b> and filenames passed to option <b>-g</b>. For capitalized file types, the search is expanded to include files with matching file signature magic bytes, as if passed to option <b>-M</b>. When a type is preceded by a `!' or a `^', excludes files of the specified type. Specifying the initial part of a type name suffices when the choice is unambiguous. This option may be repeated. The possible file types can be (<b>-t</b>list displays a list): `actionscript', `ada', `adoc', `asm', `asp', `aspx', `autoconf', `automake', `awk', `Awk', `basic', `batch', `bison', `c', `c++', `clojure', `cpp', `csharp', `css', `csv', `dart', `Dart', `delphi', `elisp', `elixir', `erlang', `fortran', `gif', `Gif', `go', `groovy', `gsp', `haskell', `html', `jade', `java', `jpeg', `Jpeg', `js', `json', `jsp', `julia', `kotlin', `less', `lex', `lisp', `lua', `m4', `make', `markdown', `matlab', `node', `Node', `objc', `objc++', `ocaml', `parrot', `pascal', `pdf', `Pdf', `perl', `Perl', `php', `Php', `png', `Png', `prolog', `python', `Python', `r', `rpm', `Rpm', `rst', `rtf', `Rtf', `ruby', `Ruby', `rust', `scala', `scheme', `seed7', `shell', `Shell', `smalltalk', `sql', `svg', `swift', `tcl', `tex', `text', `tiff', `Tiff', `tt', `typescript', `verilog', `vhdl', `vim', `xml', `Xml', `yacc', `yaml', `zig'.</dd> 
<dt><b>--tabs</b>[=<i>NUM</i>]</dt> 
<dd>Set the tab size to NUM to expand tabs for option <b>-k</b>. The value of NUM may be 1 (no expansion), 2, 4, or 8. The default size is 8.</dd> 
<dt><b>--tag</b>[=<i>TAG</i>[,<i>END</i>]]</dt> 
<dd>Disables colors to mark up matches with TAG. END marks the end of a match if specified, otherwise TAG. The default is `___'.</dd> 
<dt><b>--tree</b>, -^</dt> 
<dd>Output directories with matching files in a tree-like format for option <b>-c</b> or <b>--count</b>, <b>-l</b> or <b>--files-with-matches</b>, <b>-L</b> or <b>--files-without-match</b>. This option is enabled by <b>--pretty</b> when the output is sent to the terminal.</dd> 
<dt><b>-U</b>, <b>--ascii</b>, <b>--binary</b></dt> 
<dd>Disables Unicode matching for ASCII and binary matching. PATTERN matches bytes. For example, <b>-U</b> '\xa3' matches byte A3 (hex) instead of the Unicode code point U+00A3 represented by the UTF-8 sequence C2 A3. Input is not flagged as &quot;binary&quot; for having invalid UTF, only for having NUL (zero) bytes.</dd> 
<dt><b>-u</b>, <b>--ungroup</b></dt> 
<dd>Do not group multiple pattern matches on the same matched line. Output the matched line again for each additional pattern match.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version with linked libraries and exit.</dd> 
<dt><b>-v</b>, <b>--invert-match</b></dt> 
<dd>Selected lines are those not matching any of the specified patterns.</dd> 
<dt><b>--view</b>[=[+]COMMAND]</dt> 
<dd>Use COMMAND to view/edit a file in <b>-Q</b> query TUI by pressing CTRL-Y, +COMMAND waits for a key press after COMMAND terminated.</dd> 
<dt><b>-W</b>, <b>--with-hex</b></dt> 
<dd>Output binary matches in hexadecimal, leaving text matches alone. This option is equivalent to the <b>--binary-files</b>=with-hex option. To omit the matching line from the hex output, use both options <b>-W</b> and <b>--hexdump</b>. See also options <b>-U</b>.</dd> 
<dt><b>-w</b>, <b>--word-regexp</b></dt> 
<dd>The PATTERN is searched for as a word, such that the matching text is preceded by a non-word character and is followed by a non-word character. Word-like characters are Unicode letters, digits and connector punctuations such as underscore.</dd> 
<dt><b>--width</b>[=<i>NUM</i>]</dt> 
<dd>Truncate the output to NUM visible characters per line. The width of the terminal window is used if NUM is not specified. Note that double-width characters in the output may result in wider lines.</dd> 
<dt><b>-X</b>, <b>--hex</b></dt> 
<dd>Output matches and matching lines in hexadecimal. This option is equivalent to the <b>--binary-files</b>=hex option. To omit the matching line from the hex output use option <b>--hexdump</b>. See also option <b>-U</b>.</dd> 
<dt><b>-x</b>, <b>--line-regexp</b></dt> 
<dd>Select only those matches that exactly match the whole line, as if the patterns are surrounded by ^ and $.</dd> 
<dt><b>--xml</b></dt> 
<dd>Output file matches in XML. When <b>-H</b>, <b>-n</b>, <b>-k</b>, or <b>-b</b> is specified, additional values are output. See also options <b>--format</b> and <b>-u</b>.</dd> 
<dt><b>-Y</b>, <b>--empty</b></dt> 
<dd>Empty-matching patterns match all lines. Normally, empty matches are not output, unless a pattern starts with `^' or ends with `$'. With this option, empty-matching patterns, such as x*y?, x*y*z*, and x*(y?|z) match all lines, not only the expected pattern. This option is enabled by default in grep compatibility mode; specify option <b>--no-empty</b> to prevent matching all lines.</dd> 
<dt><b>-y</b>, <b>--any-line</b>, <b>--passthru</b></dt> 
<dd>Any line is output (passthru). Non-matching lines are output as context with a `-' separator. See also options <b>-A</b>, <b>-B</b> and <b>-C</b>.</dd> 
<dt><b>-Z</b>[best][+-~][<i>MAX</i>], <b>--fuzzy</b>[=[best][+-~][<i>MAX</i>]]</dt> 
<dd>Fuzzy mode: report approximate pattern matches within MAX errors. The default is <b>-Z</b>1: one deletion, insertion or substitution is allowed. If `+`, `-' and/or `~' is specified, then `+' allows insertions, `-' allows deletions and `~' allows substitutions. For example, <b>-Z</b>+~3 allows up to three insertions or substitutions, but no deletions. If `best' is specified, then only the best matching lines are output with the lowest cost per file. Option <b>-Z</b>best requires two passes over a file and cannot be used with standard input or Boolean queries. Option <b>--sort</b>=best orders matching files by best match. The first character of an approximate match always matches a character at the beginning of the pattern. To fuzzy match the first character, replace it with a `.' or `.?'. Option <b>-U</b> applies fuzzy matching to ASCII and bytes instead of Unicode text. No whitespace may be given between <b>-Z</b> and its argument.</dd> 
<dt><b>-z</b>, <b>--decompress</b></dt> 
<dd>Search compressed files and archives. Archives (.cpio, .pax, .tar) and compressed archives (e.g. .zip, .7z, .taz, .tgz, .tpz, .tbz, .tbz2, .tb2, .tz2, .tlz, .txz, .tzst) are searched and matching pathnames of files in archives are output in braces. When used with option <b>--zmax</b>=<i>NUM</i>, searches the contents of compressed files and archives stored within archives up to NUM levels. When <b>-g</b>, <b>-O</b>, <b>-M</b>, or <b>-t</b> is specified, searches archives for files that match the specified globs, filename extensions, file signature magic bytes, or file types, respectively; a side-effect of these options is that the compressed files and archives searched are only those with filename extensions that match known compression and archive types. Supported compression formats: gzip (.gz), compress (.Z), zip, 7z, bzip2 (.bz, .bz2, .bzip2, .tbz, .tbz2, .tb2, .tz2), xz (.xz, .txz) and lzma (requires suffix .lzma, .tlz), zstd (.zst, .zstd, .tzst), lz4 (requires suffix .lz4), brotli (requires suffix .br), bzip3 (requires suffix .bz3).</dd> 
<dt><b>--zmax</b>=<i>NUM</i></dt> 
<dd>When used with option <b>-z</b> or <b>--decompress</b>, searches the contents of compressed files and archives stored within archives by up to NUM expansion stages. The default <b>--zmax</b>=1 only permits searching uncompressed files stored in cpio, pax, tar, zip and 7z archives; compressed files and archives are detected as binary files and are effectively ignored. Specify <b>--zmax</b>=2 to search compressed files and archives stored in cpio, pax, tar, zip and 7z archives. NUM may range from 1 to 99 for up to 99 decompression and de-archiving steps. Increasing NUM values gradually degrades performance.</dd> 
<dt>Specify `ugrep <b>--help</b> WHAT' for help on WHAT.</dt> 

</dl> <h2>EXIT STATUS</h2>
<p>The <b>ugrep</b> utility exits with one of the following values:</p>
<dl> 
<dt>0</dt> 
<dd>One or more lines were selected.</dd> 
<dt>1</dt> 
<dd>No lines were selected.</dd> 
<dt>&gt;1</dt> 
<dd>An error occurred.</dd>
</dl>
<p>If <b>-q</b> or <b>--quiet</b> or <b>--silent</b> is used and a line is selected, the exit status is 0 even if an error occurred.</p> <h2>CONFIGURATION</h2>
<p>The <b>ug</b> command is intended for interactive searching and is equivalent to the <b>ugrep --config --pretty --sort</b> command to load the `.ugrep` configuration file located in the working directory or, when not found, in the home directory.</p>
<p>A configuration file contains `NAME=VALUE' pairs per line, where `NAME` is the name of a long option (without `--') and `=VALUE' is an argument, which is optional and may be omitted depending on the option. Empty lines and lines starting with a `#' are ignored.</p>
<p>The <b>--config</b>=<i>FILE</i> option and its abbreviated form <b>---</b><i>FILE</i> load the specified configuration file located in the working directory or, when not found, in the home directory. An error is produced when <i>FILE</i> is not found or cannot be read.</p>
<p>Command line options are parsed in the following order: the configuration file is loaded first, followed by the remaining options and arguments on the command line.</p>
<p>The <b>--save-config</b> option saves a `.ugrep' configuration file to the working directory with a subset of the options specified on the command line. Only part of the specified options are saved that do not cause searches to fail when combined with other options. The <b>--save-config</b>=<i>FILE</i> option saves the configuration to <i>FILE</i>. The configuration is written to standard output when <i>FILE</i> is a `-'.</p> <h2>GLOBBING</h2>
<p>Globbing is used by options <b>-g</b> (<b>--glob</b> and <b>--iglob</b>), <b>--include</b>, <b>--include-dir</b>, <b>--include-from</b>, <b>--exclude</b>, <b>--exclude-dir</b>, <b>--exclude-from</b> and <b>--ignore-files</b> to match pathnames or basenames in recursive searches. Glob arguments for these options should be quoted to prevent shell globbing.</p>
<p>Globbing with <b>--ignore-files</b> supports gitignore syntax and rules. This is also the case for all other globbing-related options, with the exception that a glob matches filenames, not directory names. If a glob ends in a path separator `/', then it matches directory names, not filenames, as if <b>--include-dir</b> or <b>--exclude-dir</b> is specified.</p>
<p>When a glob contains a path separator `/', the full pathname is matched. Otherwise the basename of a file or directory is matched. For example, <b>*.h</b> matches foo.h and bar/foo.h. <b>bar/*.h</b> matches bar/foo.h but not foo.h and not bar/bar/foo.h. Use a leading `./' or just `/' to force <b>/*.h</b> to match foo.h in the working directory but not bar/foo.h.</p>
<p>When a glob starts with a `!' or a `^' as in <b>-g</b>^<i>GLOB</i>, the match is negated. Likewise, a `!' (but not a `^') may be used with globs in the files specified <b>--include-from</b>, <b>--exclude-from</b>, and <b>--ignore-files</b> to negate the glob match. Empty lines or lines starting with a `#' are ignored.</p>
<p><b>Glob Syntax and Conventions</b></p>
<dl> 
<dt><b>*</b></dt> 
<dd>Matches anything except /.</dd> 
<dt><b>?</b></dt> 
<dd>Matches any one character except /.</dd> 
<dt><b>[abc-e]</b></dt> 
<dd>Matches one character a,b,c,d,e.</dd> 
<dt><b>[^abc-e]</b></dt> 
<dd>Matches one character not a,b,c,d,e,/.</dd> 
<dt><b>[!abc-e]</b></dt> 
<dd>Matches one character not a,b,c,d,e,/.</dd> 
<dt><b>/</b></dt> 
<dd>When used at the start of a glob, matches the working directory. When used at the end of a glob, matches directories only.</dd> 
<dt><b>**/</b></dt> 
<dd>Matches zero or more directories.</dd> 
<dt><b>/**</b></dt> 
<dd>When used at the end of a glob, matches everything after the /.</dd> 
<dt><b>\?</b></dt> 
<dd>Matches a ? or any other character specified after the backslash.</dd>
</dl>
<p><b>Glob Matching Examples</b></p>
<dl> 
<dt><b>*</b></dt> 
<dd>Matches a, b, x/a, x/y/b</dd> 
<dt><b>a</b></dt> 
<dd>Matches a, x/a, x/y/a, but not b, x/b, a/a/b</dd> 
<dt><b>/*</b></dt> 
<dd>Matches a, b, but not x/a, x/b, x/y/a</dd> 
<dt><b>/a</b></dt> 
<dd>Matches a, but not x/a, x/y/a</dd> 
<dt><b>a?b</b></dt> 
<dd>Matches axb, ayb, but not a, b, ab, a/b</dd> 
<dt><b>a[xy]b</b></dt> 
<dd>Matches axb, ayb but not a, b, azb</dd> 
<dt><b>a[a-z]b</b></dt> 
<dd>Matches aab, abb, acb, azb, but not a, b, a3b, aAb, aZb</dd> 
<dt><b>a[^xy]b</b></dt> 
<dd>Matches aab, abb, acb, azb, but not a, b, axb, ayb</dd> 
<dt><b>a[^a-z]b</b></dt> 
<dd>Matches a3b, aAb, aZb but not a, b, aab, abb, acb, azb</dd> 
<dt><b>a/*/b</b></dt> 
<dd>Matches a/x/b, a/y/b, but not a/b, a/x/y/b</dd> 
<dt><b>**/a</b></dt> 
<dd>Matches a, x/a, x/y/a, but not b, x/b.</dd> 
<dt><b>a/**/b</b></dt> 
<dd>Matches a/b, a/x/b, a/x/y/b, but not x/a/b, a/b/x</dd> 
<dt><b>a/**</b></dt> 
<dd>Matches a/x, a/y, a/x/y, but not a, b/x</dd> 
<dt><b>a\?b</b></dt> 
<dd>Matches a?b, but not a, b, ab, axb, a/b</dd>
</dl>
<p>Note that exclude glob patterns take priority over include glob patterns when specified with options -g, --exclude, --exclude-dir, --include and include-dir.</p>
<p>Option --ignore-files specifies a file with gitignore-style globs, where the default file is .gitignore. When ignore files are encountered in recursive searches, the search is narrowed by excluding filenames and directory names matching the globs; this gitignore glob-matching rule differs from option --exclude-from which requires globs ending in / to match directory names.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GREP_PATH</b></dt> 
<dd>May be used to specify a file path to pattern files. The file path is used by option <b>-f</b> to open a pattern file, when the pattern file does not exist. Defaults to /usr/local/share/ugrep/patterns when <b>GREP_PATH</b> is undefined.</dd> 
<dt><b>GREP_COLOR</b></dt> 
<dd>May be used to specify ANSI SGR parameters to highlight matches when option <b>--color</b> is used, e.g. 1;35;40 shows pattern matches in bold magenta text on a black background. Deprecated in favor of <b>GREP_COLORS</b>, but still supported.</dd> 
<dt><b>GREP_COLORS</b></dt> 
<dd>May be used to specify ANSI SGR parameters to highlight matches and other attributes when option <b>--color</b> is used. Its value is a colon-separated list of ANSI SGR parameters that defaults to <b>cx=33:mt=1;31:fn=1;35:ln=1;32:cn=1;32:bn=1;32:se=36</b> with additional parameters for TUI colors <b>:qp=1;32:qe=1;37;41:qm=1;32:ql=36:qb=1;35</b>. The <b>mt=</b>, <b>ms=</b>, and <b>mc=</b> capabilities of <b>GREP_COLORS</b> take priority over <b>GREP_COLOR</b>. Option <b>--colors</b> takes priority over <b>GREP_COLORS</b>.</dd>
</dl> <h2>GREP_COLORS</h2>
<p>Colors are specified as string of colon-separated ANSI SGR parameters of the form `what=substring', where `substring' is a semicolon-separated list of ANSI SGR codes or `k' (black), `r' (red), `g' (green), `y' (yellow), `b' (blue), `m' (magenta), `c' (cyan), `w' (white). Upper case specifies background colors. A `+' qualifies a color as bright. A foreground and a background color may be combined with one or more font properties `n' (normal), `f' (faint), `h' (highlight), `i' (invert), `u' (underline). Substrings may be specified for:</p>
<dl> 
<dt><b>sl=</b></dt> 
<dd>selected lines.</dd> 
<dt><b>cx=</b></dt> 
<dd>context lines.</dd> 
<dt><b>rv</b></dt> 
<dd>swaps the <b>sl=</b> and <b>cx=</b> capabilities when <b>-v</b> is specified.</dd> 
<dt><b>mt=</b></dt> 
<dd>matching text in any matching line.</dd> 
<dt><b>ms=</b></dt> 
<dd>matching text in a selected line. The substring <b>mt=</b> by default.</dd> 
<dt><b>mc=</b></dt> 
<dd>matching text in a context line. The substring <b>mt=</b> by default.</dd> 
<dt><b>fn=</b></dt> 
<dd>filenames.</dd> 
<dt><b>ln=</b></dt> 
<dd>line numbers.</dd> 
<dt><b>cn=</b></dt> 
<dd>column numbers.</dd> 
<dt><b>bn=</b></dt> 
<dd>byte offsets.</dd> 
<dt><b>se=</b></dt> 
<dd>separators.</dd> 
<dt><b>rv</b></dt> 
<dd>a Boolean parameter, switches <b>sl=</b> and <b>cx=</b> with option <b>-v</b>.</dd> 
<dt><b>hl</b></dt> 
<dd>a Boolean parameter, enables filename hyperlinks (<b>\33]8;;link</b>).</dd> 
<dt><b>ne</b></dt> 
<dd>a Boolean parameter, disables ``erase in line'' <b>\33[K</b>.</dd> 
<dt><b>qp=</b></dt> 
<dd>TUI prompt.</dd> 
<dt><b>qe=</b></dt> 
<dd>TUI errors.</dd> 
<dt><b>qr=</b></dt> 
<dd>TUI regex.</dd> 
<dt><b>qm=</b></dt> 
<dd>TUI regex meta characters.</dd> 
<dt><b>ql=</b></dt> 
<dd>TUI regex lists and literals.</dd> 
<dt><b>qb=</b></dt> 
<dd>TUI regex braces.</dd>
</dl> <h2>FORMAT</h2>
<p>Option <b>--format</b>=<i>FORMAT</i> specifies an output format for matches. Option <b>--replace</b>=<i>FORMAT</i> only replaces the matching patterns. Fields may be used in <i>FORMAT</i>, which expand into the following values:</p>
<dl> 
<dt><b>%[</b><i>TEXT</i><b>]F</b></dt> 
<dd>if option <b>-H</b> is used: <i>TEXT</i>, the file pathname and separator.</dd> 
<dt><b>%f</b></dt> 
<dd>the file pathname.</dd> 
<dt><b>%a</b></dt> 
<dd>the file basename without directory path.</dd> 
<dt><b>%p</b></dt> 
<dd>the directory path to the file.</dd> 
<dt><b>%z</b></dt> 
<dd>the file pathname in a (compressed) archive.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]H</b></dt> 
<dd>if option <b>-H</b> is used: <i>TEXT</i>, the quoted pathname and separator, \&quot; and \\ replace &quot; and \.</dd> 
<dt><b>%h</b></dt> 
<dd>the quoted file pathname, \&quot; and \\ replace &quot; and \.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]I</b></dt> 
<dd>if option <b>-H</b> is used: <i>TEXT</i>, the pathname as XML character data and separator.</dd> 
<dt><b>%i</b></dt> 
<dd>the file pathname as XML character data.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]N</b></dt> 
<dd>if option <b>-n</b> is used: <i>TEXT</i>, the line number and separator.</dd> 
<dt><b>%n</b></dt> 
<dd>the line number of the match.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]K</b></dt> 
<dd>if option <b>-k</b> is used: <i>TEXT</i>, the column number and separator.</dd> 
<dt><b>%k</b></dt> 
<dd>the column number of the match.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]B</b></dt> 
<dd>if option <b>-b</b> is used: <i>TEXT</i>, the byte offset and separator.</dd> 
<dt><b>%b</b></dt> 
<dd>the byte offset of the match.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]T</b></dt> 
<dd>if option <b>-T</b> is used: <i>TEXT</i> and a tab character.</dd> 
<dt><b>%t</b></dt> 
<dd>a tab character.</dd> 
<dt><b>%[</b><i>SEP</i><b>]$</b></dt> 
<dd>set field separator to <i>SEP</i> for the rest of the format fields.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]&lt;</b></dt> 
<dd>if the first match: <i>TEXT</i>.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]&gt;</b></dt> 
<dd>if not the first match: <i>TEXT</i>.</dd> 
<dt><b>%,</b></dt> 
<dd>if not the first match: a comma, same as <b>%[,]&gt;</b>.</dd> 
<dt><b>%:</b></dt> 
<dd>if not the first match: a colon, same as <b>%[:]&gt;</b>.</dd> 
<dt><b>%;</b></dt> 
<dd>if not the first match: a semicolon, same as <b>%[;]&gt;</b>.</dd> 
<dt><b>%|</b></dt> 
<dd>if not the first match: a vertical bar, same as <b>%[|]&gt;</b>.</dd> 
<dt><b>%[</b><i>TEXT</i><b>]S</b></dt> 
<dd>if not the first match: <i>TEXT</i> and separator, see also <b>%[</b><i>SEP</i><b>]$.</b></dd> 
<dt><b>%s</b></dt> 
<dd>the separator, see also <b>%[</b><i>TEXT</i><b>]S</b> and <b>%[</b><i>SEP</i><b>]$.</b></dd> 
<dt><b>%~</b></dt> 
<dd>a newline character.</dd> 
<dt><b>%M</b></dt> 
<dd>the number of matching lines</dd> 
<dt><b>%m</b></dt> 
<dd>the number of matches</dd> 
<dt><b>%O</b></dt> 
<dd>the matching line is output as a raw string of bytes.</dd> 
<dt><b>%o</b></dt> 
<dd>the match is output as a raw string of bytes.</dd> 
<dt><b>%Q</b></dt> 
<dd>the matching line as a quoted string, \&quot; and \\ replace &quot; and \.</dd> 
<dt><b>%q</b></dt> 
<dd>the match as a quoted string, \&quot; and \\ replace &quot; and \.</dd> 
<dt><b>%C</b></dt> 
<dd>the matching line formatted as a quoted C/C++ string.</dd> 
<dt><b>%c</b></dt> 
<dd>the match formatted as a quoted C/C++ string.</dd> 
<dt><b>%J</b></dt> 
<dd>the matching line formatted as a quoted JSON string.</dd> 
<dt><b>%j</b></dt> 
<dd>the match formatted as a quoted JSON string.</dd> 
<dt><b>%V</b></dt> 
<dd>the matching line formatted as a quoted CSV string.</dd> 
<dt><b>%v</b></dt> 
<dd>the match formatted as a quoted CSV string.</dd> 
<dt><b>%X</b></dt> 
<dd>the matching line formatted as XML character data.</dd> 
<dt><b>%x</b></dt> 
<dd>the match formatted as XML character data.</dd> 
<dt><b>%w</b></dt> 
<dd>the width of the match, counting wide characters.</dd> 
<dt><b>%d</b></dt> 
<dd>the size of the match, counting bytes.</dd> 
<dt><b>%e</b></dt> 
<dd>the ending byte offset of the match.</dd> 
<dt><b>%Z</b></dt> 
<dd>the edit distance cost of an approximate match with option <b>-Z</b></dd> 
<dt><b>%u</b></dt> 
<dd>select unique lines only, unless option <b>-u</b> is used.</dd> 
<dt><b>%1</b></dt> 
<dd>the first regex group capture of the match, and so on up to group <b>%9</b>, same as <b>%[1]#</b>; requires option <b>-P</b>.</dd> 
<dt><b>%[</b><i>NUM</i><b>]#</b></dt> 
<dd>the regex group capture <i>NUM</i>; requires option <b>-P</b>.</dd> 
<dt><b>%[</b><i>NUM</i><b>]b</b></dt> 
<dd>the byte offset of the group capture <i>NUM</i>; requires option <b>-P</b>. Use <b>e</b> for the ending byte offset and <b>d</b> for the byte length.</dd> 
<dt><b>%[</b><i>NUM1</i><b>|</b><i>NUM2</i><b>|</b>...<b>]#</b></dt> 
<dd>the first group capture <i>NUM</i> that matched; requires option <b>-P</b>.</dd> 
<dt><b>%[</b><i>NUM1</i><b>|</b><i>NUM2</i><b>|</b>...<b>]b</b></dt> 
<dd>the byte offset of the first group capture <i>NUM</i> that matched; requires option <b>-P</b>. Use <b>e</b> for the ending byte offset and <b>d</b> for the byte length.</dd> 
<dt><b>%[</b><i>NAME</i><b>]#</b></dt> 
<dd>the <i>NAME</i>d group capture; requires option <b>-P</b> and capturing pattern `(?&lt;NAME&gt;PATTERN)', see also <b>%G</b>.</dd> 
<dt><b>%[</b><i>NAME</i><b>]b</b></dt> 
<dd>the byte offset of the <i>NAME</i>d group capture; requires option <b>-P</b> and capturing pattern `(?&lt;NAME&gt;PATTERN)'. Use <b>e</b> for the ending byte offset and <b>d</b> for the byte length.</dd> 
<dt><b>%[</b><i>NAME1</i><b>|</b><i>NAME2|...</i><b>]#</b></dt> 
<dd>the first <i>NAME</i>d group capture that matched; requires option <b>-P</b> and capturing pattern `(?&lt;NAME&gt;PATTERN)', see also <b>%G</b>.</dd> 
<dt><b>%[</b><i>NAME1</i><b>|</b><i>NAME2|...</i><b>]b</b></dt> 
<dd>the byte offset of the first <i>NAME</i>d group capture that matched; requires option <b>-P</b> and capturing pattern `(?&lt;NAME&gt;PATTERN)'. Use <b>e</b> for the ending byte offset and <b>d</b> for the byte length.</dd> 
<dt><b>%G</b></dt> 
<dd>list of group capture indices/names that matched; requires option <b>-P</b>.</dd> 
<dt><b>%[</b><i>TEXT1</i><b>|</b><i>TEXT2</i><b>|...]G</b></dt> 
<dd>list of <i>TEXT</i> indexed by group capture indices that matched; requires option <b>-P</b>.</dd> 
<dt><b>%g</b></dt> 
<dd>the group capture index/name matched or 1; requires option <b>-P</b>.</dd> 
<dt><b>%[</b><i>TEXT1</i><b>|</b><i>TEXT2</i><b>|</b>...<b>]g</b></dt> 
<dd>the first <i>TEXT</i> indexed by the first group capture index that matched; requires option <b>-P</b>.</dd> 
<dt><b>%%</b></dt> 
<dd>the percentage sign.</dd>
</dl>
<p>Formatted output is written without a terminating newline, unless <b>%~</b> or `\n' is explicitly specified in the format string.</p>
<p>The <b>[</b><i>TEXT</i><b>]</b> part of a field is optional and may be omitted. When present, the argument must be placed in <b>[]</b> brackets, for example <b>%[,]F</b> to output a comma, the pathname, and a separator.</p>
<p><b>%[</b><i>SEP</i><b>]$</b> and <b>%u</b> are switches and do not send anything to the output.</p>
<p>The separator used by the <b>%F</b>, <b>%H</b>, <b>%I</b>, <b>%N</b>, <b>%K</b>, <b>%B</b>, <b>%S</b> and <b>%G</b> fields may be changed by preceding the field by <b>%[</b><i>SEP</i><b>]$</b>. When <b>[</b><i>SEP</i><b>]</b> is not provided, this reverts the separator to the default separator or the separator specified with <b>--separator</b>.</p>
<p>Formatted output is written for each matching pattern, which means that a line may be output multiple times when patterns match more than once on the same line. If field <b>%u</b> is specified anywhere in a format string, matching lines are output only once, unless option <b>-u</b>, <b>--ungroup</b> is specified or when more than one line of input matched the search pattern.</p>
<p>Additional formatting options:</p>
<dl> 
<dt><b>--format-begin</b>=<i>FORMAT</i></dt> 
<dd>the <i>FORMAT</i> when beginning the search.</dd> 
<dt><b>--format-open</b>=<i>FORMAT</i></dt> 
<dd>the <i>FORMAT</i> when opening a file and a match was found.</dd> 
<dt><b>--format-close</b>=<i>FORMAT</i></dt> 
<dd>the <i>FORMAT</i> when closing a file and a match was found.</dd> 
<dt><b>--format-end</b>=<i>FORMAT</i></dt> 
<dd>the <i>FORMAT</i> when ending the search.</dd>
</dl>
<p>The context options <b>-A</b>, <b>-B</b>, <b>-C</b>, <b>-y</b>, and display options <b>--break</b>, <b>--heading</b>, <b>--color</b>, <b>-T</b>, and <b>--null</b> have no effect on formatted output.</p> <h2>EXAMPLES</h2>
<p>Display lines containing the word `patricia' in `myfile.txt':</p>
<dl> 
 
<dd>$ ugrep -w patricia myfile.txt</dd>
</dl>
<p>Display lines containing the word `patricia', ignoring case:</p>
<dl> 
 
<dd>$ ugrep -wi patricia myfile.txt</dd>
</dl>
<p>Display lines approximately matching the word `patricia', ignoring case and allowing up to 2 spelling errors using fuzzy search:</p>
<dl> 
 
<dd>$ ugrep -Z2 -wi patricia myfile.txt</dd>
</dl>
<p>Count the number of lines containing `patricia', ignoring case:</p>
<dl> 
 
<dd>$ ugrep -cwi patricia myfile.txt</dd>
</dl>
<p>Count the number of words `patricia', ignoring case:</p>
<dl> 
 
<dd>$ ugrep -cowi patricia myfile.txt</dd>
</dl>
<p>List lines with `amount' and a decimal, ignoring case (space is AND):</p>
<dl> 
 
<dd>$ ugrep -i -% 'amount \d+(\.\d+)?' myfile.txt</dd>
</dl>
<p>The same Boolean search query, but with options <b>-e</b> and <b>--and</b>:</p>
<dl> 
 
<dd>$ ugrep -wi -e amount --and '\d+(\.\d+)?' myfile.txt</dd>
</dl>
<p>List all Unicode words in a file:</p>
<dl> 
 
<dd>$ ugrep -o '\w+' myfile.txt</dd>
</dl>
<p>List the laughing face emojis (Unicode code points U+1F600 to U+1F60F):</p>
<dl> 
 
<dd>$ ugrep -o '[\x{1F600}-\x{1F60F}]' myfile.txt</dd>
</dl>
<p>Check if a file contains any non-ASCII (i.e. Unicode) characters:</p>
<dl> 
 
<dd>$ ugrep -q '[^[:ascii:]]' myfile.txt &amp;&amp; echo &quot;contains Unicode&quot;</dd>
</dl>
<p>Display the line and column number of `FIXME' in C++ files using recursive search, with one line of context before and after a matched line:</p>
<dl> 
 
<dd>$ ugrep -C1 -R -n -k -tc++ FIXME</dd>
</dl>
<p>Display the line and column number of `FIXME' in long Javascript files using recursive search, showing only matches with up to 10 characters of context before and after:</p>
<dl> 
 
<dd>$ ugrep -o -C20 -R -n -k -tjs FIXME</dd>
</dl>
<p>Find blocks of text between lines matching BEGIN and END by using a lazy quantifier `*?' to match only what is necessary and pattern `\n' to match newlines:</p>
<dl> 
 
<dd>$ ugrep -n 'BEGIN.*\n(.*\n)*?.*END' myfile.txt</dd>
</dl>
<p>Likewise, list the C/C++ comments in a file and line numbers:</p>
<dl> 
 
<dd>$ ugrep -n -e '//.*' -e '/\*(.*\n)*?.*\*+\/' myfile.cpp</dd>
</dl>
<p>The same, but using predefined pattern c++/comments:</p>
<dl> 
 
<dd>$ ugrep -n -f c++/comments myfile.cpp</dd>
</dl>
<p>List the lines that need fixing in a C/C++ source file by looking for the word `FIXME' while skipping any `FIXME' in quoted strings:</p>
<dl> 
 
<dd>$ ugrep -e FIXME -N '&quot;(\\.|\\\r?\n|[^\\\n&quot;])*&quot;' myfile.cpp</dd>
</dl>
<p>The same, but using predefined pattern cpp/zap_strings:</p>
<dl> 
 
<dd>$ ugrep -e FIXME -f cpp/zap_strings myfile.cpp</dd>
</dl>
<p>Find lines with `FIXME' or `TODO', showing line numbers:</p>
<dl> 
 
<dd>$ ugrep -n -e FIXME -e TODO myfile.cpp</dd>
</dl>
<p>Find lines with `FIXME' that also contain `urgent':</p>
<dl> 
 
<dd>$ ugrep -n -e FIXME --and urgent myfile.cpp</dd>
</dl>
<p>The same, but with a Boolean query pattern (a space is AND):</p>
<dl> 
 
<dd>$ ugrep -n -% 'FIXME urgent' myfile.cpp</dd>
</dl>
<p>Find lines with `FIXME' that do not also contain `later':</p>
<dl> 
 
<dd>$ ugrep -n -e FIXME --andnot later myfile.cpp</dd>
</dl>
<p>The same, but with a Boolean query pattern (a space is AND, - is NOT):</p>
<dl> 
 
<dd>$ ugrep -n -% 'FIXME -later' myfile.cpp</dd>
</dl>
<p>Output a list of line numbers of lines with `FIXME' but not `later':</p>
<dl> 
 
<dd>$ ugrep -e FIXME --andnot later --format='%,%n' myfile.cpp</dd>
</dl>
<p>Recursively list all files with both `FIXME' and `LICENSE' anywhere in the file, not necessarily on the same line:</p>
<dl> 
 
<dd>$ ugrep -l -%% 'FIXME LICENSE'</dd>
</dl>
<p>Find lines with `FIXME' in the C/C++ files stored in a tarball:</p>
<dl> 
 
<dd>$ ugrep -z -tc++ -n FIXME project.tgz</dd>
</dl>
<p>Recursively find lines with `FIXME' in C/C++ files, but do not search any `bak' and `old' directories:</p>
<dl> 
 
<dd>$ ugrep -n FIXME -tc++ -g^bak/,^old/</dd>
</dl>
<p>Recursively search for the word `copyright' in cpio, jar, pax, tar, zip, 7z archives, compressed and regular files, and in PDFs using a PDF filter:</p>
<dl> 
 
<dd>$ ugrep -z -w --filter='pdf:pdftotext % -' copyright</dd>
</dl>
<p>Match the binary pattern `A3hhhhA3' (hex) in a binary file without Unicode pattern matching <b>-U</b> (which would otherwise match `\xaf' as a Unicode character U+00A3 with UTF-8 byte sequence C2 A3) and display the results in hex with <b>--hexdump</b> with <b>C1</b> to output one hex line before and after each match:</p>
<dl> 
 
<dd>$ ugrep -U --hexdump=C1 '\xa3[\x00-\xff]{2}\xa3' a.out</dd>
</dl>
<p>Hexdump an entire file using a pager for viewing:</p>
<dl> 
 
<dd>$ ugrep -X --pager '' a.out</dd>
</dl>
<p>List all files that are not ignored by one or more `.gitignore':</p>
<dl> 
 
<dd>$ ugrep -l '' --ignore-files</dd>
</dl>
<p>List all files containing a RPM signature, located in the `rpm' directory and recursively below up to two levels deeper (3 levels total):</p>
<dl> 
 
<dd>$ ugrep -3 -l -tRpm '' rpm/</dd>
</dl>
<p>Monitor the system log for bug reports and ungroup multiple matches from matching lines into separate lines:</p>
<dl> 
 
<dd>$ tail -f /var/log/system.log | ugrep -u -i -w bug</dd>
</dl>
<p>Interactive fuzzy search with Boolean search queries:</p>
<dl> 
 
<dd>$ ugrep -Q -l -% -Z2 --sort=best</dd>
</dl>
<p>Display all words in a MacRoman-encoded file that has CR newlines:</p>
<dl> 
 
<dd>$ ugrep --encoding=MACROMAN '\w+' mac.txt</dd>
</dl>
<p>Display options related to &quot;fuzzy&quot; searching:</p>
<dl> 
 
<dd>$ ugrep --help fuzzy</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2021-2025 Robert A. van Engelen &lt;engelen@acm.org&gt;</p>
<p><b>ugrep</b> is released under the BSD-3 license. All parts of the software have reasonable copyright terms permitting free redistribution. This includes the ability to reuse all or parts of the ugrep source tree.</p> <h2>SEE ALSO</h2>
<p>ugrep-indexer(1), <a href="/docs/linux/man/1-grep/">grep</a>(1), <a href="/docs/linux/man/1-zgrep/">zgrep</a>(1).</p> <h2>BUGS</h2>
<p>Report bugs at: &lt;https://github.com/Genivia/ugrep/issues&gt;</p>
