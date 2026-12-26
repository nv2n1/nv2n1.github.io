---
title: "fdfind(1)"
name: "fdfind"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdfind/"
description: "fd – find entries in the filesystem"
---

<p>fd – find entries in the filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>fd [-HIEsiaLp0hV] [-d depth]
    [-t filetype] [-e ext] [-E
    exclude] [-c when] [-j num] [-x
    cmd] [pattern [path...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>fd</b> is a simple, fast and user-friendly alternative to <b><a href="/docs/linux/man/1-find/">find</a></b>(1).</p>
<p>By default <b>fd</b> uses regular expressions for the pattern. However, this can be changed to use simple glob patterns with the '--glob' option.</p>
<p>By default <b>fd</b> will exclude hidden files and directories, as well as any files that match gitignore rules or ignore rules in .ignore or .fdignore files.</p>
<p>If you wish to search all files in a specific directory, you can use '' or . as the search pattern, to match all files. Or you can use the '--search-path' option to specify the path(s) instead of the positional parameter.</p>
<p>Options may be given anywhere on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H, --hidden</b></dt> 
<dd>Include hidden files and directories in the search results (default: hidden files and directories are skipped). The flag can be overridden with '--no-hidden'.</dd>
<dd>Ignored files are still excluded unless --no-ignore or --no-ignore-vcs is also used.</dd></dl>
<dl> 
<dt><b>-I, --no-ignore</b></dt> 
<dd>Show search results from files and directories that would otherwise be ignored by</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>.gitignore</i></dd> 
<dt>•</dt> 
<dd><i>.git/info/exclude</i></dd> 
<dt>•</dt> 
<dd>The global gitignore configuration (by default <i>$HOME/.config/git/ignore</i>)</dd> 
<dt>•</dt> 
<dd><i>.ignore</i></dd> 
<dt>•</dt> 
<dd><i>.fdignore</i></dd> 
<dt>•</dt> 
<dd>The global fd ignore file (usually <i>$HOME/.config/fd/ignore</i> )</dd>
<dd>The flag can be overridden with '--ignore'.</dd></dl>
<dl> 
<dt><b>-u, --unrestricted</b></dt> 
<dd>Perform an unrestricted search, including ignored and hidden files. This is an alias for '--hidden --no-ignore'.</dd> 
<dt><b>--no-ignore-vcs</b></dt> 
<dd>Show search results from files and directories that would otherwise be ignored by gitignore files including <i>.gitignore</i>, <i>.git/info/exclude</i>, and the global gitignore configuration (<i>core.excludesFile</i> git setting, which defaults to <i>$HOME/.config/git/ignore</i>). The flag can be overridden with '--ignore-vcs'.</dd> 
<dt><b>--no-require-git</b></dt> 
<dd>Do not require a git repository to respect gitignores. By default, fd will only respect global gitignore rules, .gitignore rules and local exclude rules if fd detects that you are searching inside a git repository. This flag allows you to relax this restriction such that fd will respect all git related ignore rules regardless of whether you’re searching in a git repository or not. The flag can be overridden with '--require-git'.</dd> 
<dt><b>--no-ignore-parent</b></dt> 
<dd>Show search results from files and directories that would otherwise be ignored by gitignore files in parent directories.</dd> 
<dt><b>-s, --case-sensitive</b></dt> 
<dd>Perform a case-sensitive search. By default, fd uses case-insensitive searches, unless the pattern contains an uppercase character (smart case).</dd> 
<dt><b>-i, --ignore-case</b></dt> 
<dd>Perform a case-insensitive search. By default, fd uses case-insensitive searches, unless the pattern contains an uppercase character (smart case).</dd> 
<dt><b>-g, --glob</b></dt> 
<dd>Perform a glob-based search instead of a regular expression search. If combined with the '--full-path' option, '**' can be used to match multiple path components.</dd> 
<dt><b>--regex</b></dt> 
<dd>Perform a regular-expression based search (default). This can be used to override --glob.</dd> 
<dt><b>-F, --fixed-strings</b></dt> 
<dd>Treat the pattern as a literal string instead of a regular expression. Note that this also performs substring comparison. If you want to match on an exact filename, consider using '--glob'.</dd> 
<dt><b>--and </b><i>pattern</i></dt> 
<dd>Add additional required search patterns, all of which must be matched. Multiple additional patterns can be specified. The patterns are regular expressions, unless '--glob' or '--fixed-strings' is used.</dd> 
<dt><b>-a, --absolute-path</b></dt> 
<dd>Shows the full path starting from the root as opposed to relative paths. The flag can be overridden with '--relative-path'.</dd> 
<dt><b>-l, --list-details</b></dt> 
<dd>Use a detailed listing format like 'ls -l'. This is basically an alias for '--exec-batch ls -l' with some additional 'ls' options. This can be used to see more metadata, to show symlink targets and to achieve a deterministic sort order.</dd> 
<dt><b>-L, --follow</b></dt> 
<dd>By default, fd does not descend into symlinked directories. Using this flag, symbolic links are also traversed. The flag can be overridden with '--no-follow'.</dd> 
<dt><b>-p, --full-path</b></dt> 
<dd>By default, the search pattern is only matched against the filename (or directory name). Using this flag, the <i>pattern</i> is matched against the full path.</dd> 
<dt><b>-0, --print0</b></dt> 
<dd>Separate search results by the null character (instead of newlines). Useful for piping results to <i>xargs</i>.</dd> 
<dt><b>--max-results count</b></dt> 
<dd>Limit the number of search results to 'count' and quit immediately.</dd> 
<dt><b>-1</b></dt> 
<dd>Limit the search to a single result and quit immediately. This is an alias for '--max-results=1'.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>When the flag is present, the program does not print anything and will instead exit with a code of 0 if there is at least one search result. Otherwise, the exit code will be 1. This is mainly for usage in scripts and can be faster than checking for output because the search can be stopped early after the first match. <b>--has-results</b> can be used as an alias.</dd> 
<dt><b>--show-errors</b></dt> 
<dd>Enable the display of filesystem errors for situations such as insufficient permissions or dead symlinks.</dd> 
<dt><b>--strip-cwd-prefix [when]</b></dt> 
<dd>By default, relative paths are prefixed with './' when -x/--exec, -X/--exec-batch, or -0/--print0 are given, to reduce the risk of a path starting with '-' being treated as a command line option. Use this flag to change this behavior. If this flag is used without a value, it is equivalent to passing &quot;always&quot;. Possible values are:</dd>
</dl> <dl> 
<dt>never</dt> 
<dd>Never strip the ./ at the beginning of paths</dd> 
<dt>always</dt> 
<dd>Always strip the ./ at the beginning of paths</dd> 
<dt>auto</dt> 
<dd>Only strip if used with --exec, --exec-batch, or --print0. That is, it resets to the default behavior.</dd>
</dl> <dl> 
<dt><b>--one-file-system, --mount, --xdev</b></dt> 
<dd>By default, fd will traverse the file system tree as far as other options dictate. With this flag, fd ensures that it does not descend into a different file system than the one it started in. Comparable to the -mount or -xdev filters of <a href="/docs/linux/man/1-find/">find</a>(1).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-d, --max-depth </b><i>d</i></dt> 
<dd>Limit directory traversal to at most <i>d</i> levels of depth. By default, there is no limit on the search depth.</dd> 
<dt><b>--min-depth </b><i>d</i></dt> 
<dd>Only show search results starting at the given depth. See also: '--max-depth' and '--exact-depth'.</dd> 
<dt><b>--exact-depth </b><i>d</i></dt> 
<dd>Only show search results at the exact given depth. This is an alias for '--min-depth &lt;depth&gt; --max-depth &lt;depth&gt;'.</dd> 
<dt><b>--prune</b></dt> 
<dd>Do not traverse into matching directories.</dd> 
<dt><b>-t, --type </b><i>filetype</i></dt> 
<dd>Filter search by type:</dd>
</dl> <dl> 
<dt>f, file</dt> 
<dd>regular files</dd> 
<dt>d, dir, directory</dt> 
<dd>directories</dd> 
<dt>l, symlink</dt> 
<dd>symbolic links</dd> 
<dt>b, block-device</dt> 
<dd>block devices</dd> 
<dt>c, char-device</dt> 
<dd>character devices</dd> 
<dt>s, socket</dt> 
<dd>sockets</dd> 
<dt>p, pipe</dt> 
<dd>named pipes (FIFOs)</dd> 
<dt>x, executable</dt> 
<dd>executable (files)</dd> 
<dt>e, empty</dt> 
<dd>empty files or directories</dd>
</dl> 
<p>This option can be specified more than once to include multiple file types. Searching for '--type file --type symlink' will show both regular files as well as symlinks. Note that the 'executable' and 'empty' filters work differently: '--type executable' implies '--type file' by default. And '--type empty' searches for empty files and directories, unless either '--type file' or '--type directory' is specified in addition.</p><p>Examples: <br/> - Only search for files: <br/> fd --type file … <br/> fd -tf … <br/> - Find both files and symlinks <br/> fd --type file --type symlink … <br/> fd -tf -tl … <br/> - Find executable files: <br/> fd --type executable <br/> fd -tx <br/> - Find empty files: <br/> fd --type empty --type file <br/> fd -te -tf <br/> - Find empty directories: <br/> fd --type empty --type directory <br/> fd -te -td</p> <dl> 
<dt><b>-e, --extension </b><i>ext</i></dt> 
<dd>Filter search results by file extension <i>ext</i>. This option can be used repeatedly to allow for multiple possible file extensions. <p>If you want to search for files without extension, you can use the regex '^[^.]+$' as a normal search pattern.</p> </dd> 
<dt><b>-E, --exclude </b><i>pattern</i></dt> 
<dd>Exclude files/directories that match the given glob pattern. This overrides any other ignore logic. Multiple exclude patterns can be specified. Examples: <br/> --exclude '*.pyc' <br/> --exclude node_modules</dd> 
<dt><b>--ignore-contain </b><i>name</i></dt> 
<dd>Exclude directories that (directly) contain the given name. This option can be specified multiple times.</dd> 
<dt><b>--ignore-file </b><i>path</i></dt> 
<dd>Add a custom ignore-file in '.gitignore' format. These files have a low precedence.</dd> 
<dt><b>-c, --color </b><i>when</i></dt> 
<dd>Declare <i>when</i> to colorize search results:</dd>
</dl> <dl> 
<dt>auto</dt> 
<dd>Colorize output when standard output is connected to terminal (default).</dd> 
<dt>never</dt> 
<dd>Do not colorize output.</dd> 
<dt>always</dt> 
<dd>Always colorize output.</dd>
</dl> <dl> 
<dt><b>--hyperlink</b></dt> 
<dd>Specify whether the output should use terminal escape codes to indicate a hyperlink to a file url pointing to the path. <p>The value can be auto, always, or never.</p> <p>Currently, the default is &quot;never&quot;, and if the option is used without an argument &quot;auto&quot; is used. In the future this may be changed to &quot;auto&quot; and &quot;always&quot;.</p> </dd>
</dl> <dl> 
<dt>auto</dt> 
<dd>Only output hyperlinks if color is also enabled, as a proxy for whether terminal escape codes are acceptable.</dd> 
<dt>never</dt> 
<dd>Never output hyperlink escapes.</dd> 
<dt>always</dt> 
<dd>Always output hyperlink escapes, regardless of color settings.</dd>
</dl> <dl> 
<dt><b>-j, --threads </b><i>num</i></dt> 
<dd>Set number of threads to use for searching &amp; executing (default: number of available CPU cores).</dd> 
<dt><b>-S, --size </b><i>size</i></dt> 
<dd>Limit results based on the size of files using the format <i>&lt;+-&gt;&lt;NUM&gt;&lt;UNIT&gt;</i></dd>
</dl> <dl> 
<dt>'+'</dt> 
<dd>file size must be greater than or equal to this</dd> 
<dt>'-'</dt> 
<dd>file size must be less than or equal to this</dd>
</dl>
<p>If neither '+' nor '-' is specified, file size must be exactly equal to this.</p>
<dl> 
<dt>'NUM'</dt> 
<dd>The numeric size (e.g. 500)</dd> 
<dt>'UNIT'</dt> 
<dd>The units for NUM. They are not case-sensitive. Allowed unit values:</dd>
</dl> <dl> 
<dt>'b'</dt> 
<dd>bytes</dd> 
<dt>'k'</dt> 
<dd>kilobytes (base ten, 10^3 = 1000 bytes)</dd> 
<dt>'m'</dt> 
<dd>megabytes</dd> 
<dt>'g'</dt> 
<dd>gigabytes</dd> 
<dt>'t'</dt> 
<dd>terabytes</dd> 
<dt>'ki'</dt> 
<dd>kibibytes (base two, 2^10 = 1024 bytes)</dd> 
<dt>'mi'</dt> 
<dd>mebibytes</dd> 
<dt>'gi'</dt> 
<dd>gibibytes</dd> 
<dt>'ti'</dt> 
<dd>tebibytes</dd>
</dl> <dl> 
<dt><b>--changed-within </b><i>date|duration</i></dt> 
<dd>Filter results based on the file modification time. Files with modification timestamps greater than the argument will be returned. The argument can be provided as a duration (<i>10h, 1d, 35min</i>) or as a specific point in time as full RFC3339 format with time zone, as a date or datetime in the local time zone (<i>YYYY-MM-DD</i> or <i>YYYY-MM-DD HH:MM:SS</i>), or as the prefix '@' followed by the number of seconds since the Unix epoch (@[0-9]+). <b>--change-newer-than</b>, <b>--newer</b> or <b>--changed-after</b> can be used as aliases. <p>Examples: <br/> --changed-within 2weeks <br/> --change-newer-than &quot;2018-10-27 10:00:00&quot; <br/> --newer 2018-10-27 <br/> --changed-after @1704067200</p> </dd> 
<dt><b>--changed-before </b><i>date|duration</i></dt> 
<dd>Filter results based on the file modification time. Files with modification timestamps less than the argument will be returned. The argument can be provided as a duration (<i>10h, 1d, 35min</i>) or as a specific point in time as full RFC3339 format with time zone, as a date or datetime in the local time zone (<i>YYYY-MM-DD</i> or <i>YYYY-MM-DD HH:MM:SS</i>), or as the prefix '@' followed by the number of seconds since the Unix epoch (@[0-9]+). <b>--change-older-than</b> or <b>--older</b> can be used as aliases. <p>Examples: <br/> --changed-before &quot;2018-10-27 10:00:00&quot; <br/> --change-older-than 2weeks <br/> --older @1704067200</p> </dd> 
<dt><b>-o, --owner </b><i>[user][:group]</i></dt> 
<dd>Filter files by their user and/or group. Format: [(user|uid)][:(group|gid)]. Either side is optional. Precede either side with a '!' to exclude files instead. <p>Examples: <br/> --owner john <br/> --owner :students <br/> --owner &quot;!john:students&quot;</p> </dd> 
<dt><b>-C, --base-directory </b><i>path</i></dt> 
<dd>Change the current working directory of fd to the provided path. This means that search results will be shown with respect to the given base path. Note that relative paths which are passed to fd via the positional <i>path</i> argument or the <b>--search-path</b> option will also be resolved relative to this directory.</dd> 
<dt><b>--path-separator </b><i>separator</i></dt> 
<dd>Set the path separator to use when printing file paths. The default is the OS-specific separator ('/' on Unix, '\' on Windows).</dd> 
<dt><b>--search-path </b><i>search-path</i></dt> 
<dd>Provide paths to search as an alternative to the positional <i>path</i> argument. Changes the usage to ´fd [FLAGS/OPTIONS] --search-path PATH --search-path PATH2 [PATTERN]´</dd> 
<dt><b>--format </b><i>fmt</i></dt> 
<dd>Specify a template string that is used for printing a line for each file found. <p>The following placeholders are substituted into the string for each file before printing:</p> </dd>
</dl> <dl> 
<dt>{}</dt> 
<dd>path (of the current search result)</dd> 
<dt>{/}</dt> 
<dd>basename</dd> 
<dt>{//}</dt> 
<dd>parent directory</dd> 
<dt>{.}</dt> 
<dd>path without file extension</dd> 
<dt>{/.}</dt> 
<dd>basename without file extension</dd> 
<dt>&#123;&#123;</dt> 
<dd>literal '{' (an escape sequence)</dd> 
<dt>}}</dt> 
<dd>literal '}' (an escape sequence)</dd>
</dl>
<p>Notice that you can use &quot;{{&quot; and &quot;}}&quot; to escape &quot;{&quot; and &quot;}&quot; respectively, which is especially useful if you need to include the literal text of one of the above placeholders.</p> <dl> 
<dt><b>-x, --exec </b><i>command</i></dt> 

</dl>
<p>Execute <i>command</i> for each search result in parallel (use --threads=1 for sequential command execution).</p><p>Note that all subsequent positional arguments are considered to be arguments to the <i>command</i> - not to fd. It is therefore recommended to place the -x/--exec option last. Alternatively, you can supply a ';' argument to end the argument list and continue with more fd options. Most shells require ';' to be escaped: '\;'. This option can be specified multiple times, in which case all commands are run for each file found, in the order they are provided. In that case, you must supply a ';' argument for all but the last commands.</p>
<p>If parallelism is enabled, the order commands will be executed in is non-deterministic. And even with --threads=1, the order is determined by the operating system and may not be what you expect. Thus, it is recommended that you don't rely on any ordering of the results.</p>
<p>Before executing the command, any placeholder patterns in the command are replaced with the corresponding values for the current file. The same placeholders are used as in the &quot;--format&quot; option.</p>
<p>If no placeholder is present, an implicit &quot;{}&quot; at the end is assumed.</p>
<p>If --print0 is also given, then a null character (\0) will be printed between the output for each found entry. This allows another program to easily distinguish the output for each file if the command(s) produce multiple lines.</p>
<p>Examples:</p>
<p> <br/> - find all *.zip files and unzip them:</p>
<p> <br/> fd -e zip -x unzip</p>
<p> <br/> - find *.h and *.cpp files and run &quot;clang-format -i ..&quot; for each of them:</p>
<p> <br/> fd -e h -e cpp -x clang-format -i</p>
<p> <br/> - Convert all *.jpg files to *.png files:</p>
<p> <br/> fd -e jpg -x convert {} {.}.png</p>
<p> <br/> - Run stat for each *.txt file, separated by null characters</p>
<p> <br/> fd -0 -e txt -x stat</p> <dl> 
<dt><b>-X, --exec-batch </b><i>command</i></dt> 

</dl>
<p>Execute <i>command</i> once, with all search results as arguments.</p><p>The order of the arguments is non-deterministic and should not be relied upon.</p>
<p>This uses the same placeholders as &quot;--format&quot; and &quot;--exec&quot;, but instead of expanding once per command invocation each argument containing a placeholder is expanding for every file in a batch and passed as separate arguments.</p>
<p>If no placeholder is present, an implicit &quot;{}&quot; at the end is assumed.</p>
<p>Like --exec, subsequent arguments are assumed to be part of <i>command</i> until either the end of command arguments or a ';' argument. See above.</p>
<p>Like --exec, this can be used multiple times, in which case each command will be run in the order given.</p>
<p>Examples:</p>
<p> <br/> - Find all test_*.py files and open them in your favorite editor:</p>
<p> <br/> fd -g 'test_*.py' -X vim</p>
<p> <br/> Note that this executes a single &quot;vim&quot; process with all search results as arguments.</p>
<p> <br/> - Find all *.rs files and count the lines with &quot;wc -l ...&quot;:</p>
<p> <br/> fd -e rs -X wc -l</p> <dl> 
<dt><b>--batch-size </b><i>size</i></dt> 
<dd>Maximum number of arguments to pass to the command given with -X. If the number of results is greater than the given size, the command given with -X is run again with remaining arguments. A batch size of zero means there is no limit (default), but note that batching might still happen due to OS restrictions on the maximum length of command lines.</dd>
</dl> <h2>PATTERN SYNTAX</h2>
<p>The regular expression syntax used by fd is documented here:</p>
<p> <br/> https://docs.rs/regex/1.0.0/regex/#syntax</p>
<p>The glob syntax is documented here:</p>
<p> <br/> https://docs.rs/globset/#syntax</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LS_COLORS</b></dt> 
<dd>Determines how to colorize search results, see <b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1)<b>.</b></dd> 
<dt><b>NO_COLOR</b></dt> 
<dd>Disables colorized output.</dd> 
<dt><b>XDG_CONFIG_HOME, HOME</b></dt> 
<dd>Used to locate the global ignore file. If <b>XDG_CONFIG_HOME</b> is set, use <i>$XDG_CONFIG_HOME/fd/ignore</i>. Otherwise, use <i>$HOME/.config/fd/ignore</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>.fdignore</b></dt> 
<dd>This file works similarly to a .gitignore file anywhere in the searched tree and specifies patterns that should be excluded from the search. However, this file is specific to fd, and will be used even if the --no-ignore-vcs option is used.</dd> 
<dt><b>$XDG_CONFIG_HOME/fd/ignore</b></dt> 
<dd>Global ignore file. Unless ignore mode is turned off (such as with --no-ignore) ignore entries in this file will be ignored, as if it was an .fdignore file in the current directory.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Find files and directories that match the pattern '<i>needle</i>':</dt> 
<dd>$ fd needle</dd> 
<dt>Start a search in a given directory (<i>/var/log</i>):</dt> 
<dd>$ fd nginx /var/log</dd> 
<dt>Find all Python files (all files with the extension <i>.py</i>) in the current directory:</dt> 
<dd>$ fd -e py</dd> 
<dt>Open all search results with vim:</dt> 
<dd>$ fd pattern -X vim</dd>
</dl> <h2>Tips and Tricks</h2>
<dl> 
<dt>•</dt> 
<dd>If you add &quot;.git/&quot; to your global ignore file ($XDG_CONFIG_HOME/fd/ignore), then &quot;.git&quot; folders will be ignored by default, even when the --hidden option is used.</dd> 
<dt>•</dt> 
<dd>You can use a shell alias or a wrapper script in order to pass desired flags to fd by default. For example if you do not like the default behavior of respecting gitignore, you can use `alias fd=&quot;/usr/bin/fd --no-ignore-vcs&quot;` in your .bashrc to create an alias for fd that doesn't ignore git files by default.</dd>
</dl> <h2>BUGS</h2>
<p>Bugs can be reported on GitHub: https://github.com/sharkdp/fd/issues</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1)</p>
