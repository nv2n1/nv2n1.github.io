---
title: "eza(1)"
name: "eza"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eza/"
description: "eza – a modern replacement for ls"
---

<p>eza – a modern replacement for ls</p> <h2>SYNOPSIS</h2>
<p>eza [options] [files...]</p><p>eza is a modern replacement for ls. It uses colours for information by default, helping you distinguish between many types of files, such as whether you are the owner, or in the owning group.</p><p>It also has extra features not present in the original ls, such as viewing the Git status for a directory, or recursing into directories with a tree view.</p><h2>EXAMPLES</h2>
<dl> 
<dt>eza</dt> 
<dd>Lists the contents of the current directory in a grid.</dd> 
<dt>eza --oneline --reverse --sort=size</dt> 
<dd>Displays a list of files with the largest at the top.</dd> 
<dt>eza --long --header --inode --git</dt> 
<dd>Displays a table of files with a header, showing each file’s metadata, inode, and Git status.</dd> 
<dt>eza --long --tree --level=3</dt> 
<dd>Displays a tree of files, three levels deep, as well as each file’s metadata.</dd>
</dl> <h2>META OPTIONS</h2>
<dl> 
<dt>--help</dt> 
<dd>Show list of command-line options.</dd> 
<dt>-v, --version</dt> 
<dd>Show version of eza.</dd>
</dl> <h2>DISPLAY OPTIONS</h2>
<dl> 
<dt>-1, --oneline</dt> 
<dd>Display one entry per line.</dd> 
<dt>--absolute=WHEN</dt> 
<dd>Display entries with their absolute path.</dd>
</dl>
<p>Valid settings are `on', `follow', and `off'. When used without a value, defaults to `on'.</p>
<p>`on': Show absolute paths for all entries. `follow': Show absolute paths and resolve symbolic links to their targets. `off': Show relative paths (default behavior).</p>
<dl> 
<dt>-F, --classify=WHEN</dt> 
<dd>Display file kind indicators next to file names.</dd>
</dl>
<p>Valid settings are ‘always’, ‘automatic’ (or ‘auto’ for short), and ‘never’. When used without a value, defaults to ‘automatic’.</p>
<p>automatic or auto will display file kind indicators only when the standard output is connected to a real terminal. If eza is ran while in a tty, or the output of eza is either redirected to a file or piped into another program, file kind indicators will not be used. Setting this option to ‘always’ causes eza to always display file kind indicators, while ‘never’ disables the use of file kind indicators.</p>
<dl> 
<dt>-G, --grid</dt> 
<dd>Display entries as a grid (default).</dd> 
<dt>-l, --long</dt> 
<dd>Display extended file metadata as a table.</dd> 
<dt>-R, --recurse</dt> 
<dd>Recurse into directories.</dd> 
<dt>-T, --tree</dt> 
<dd>Recurse into directories as a tree.</dd> 
<dt>--code[=MODE]</dt> 
<dd>Print a lines-of-code summary by language instead of listing files, in the spirit of tools like tokei and cloc.</dd>
</dl>
<p>The given paths (or the current directory) are walked recursively, honouring a git repository’s .gitignore when one is present, and each recognised language is reported with its file, line, code, comment, and blank counts, plus a bar visualising its share of the code. Valid modes are ‘lines’, ‘percent’, and ‘both’ (the default).</p>
<dl> 
<dt>--follow-symlinks</dt> 
<dd>Drill down into symbolic links that point to directories.</dd> 
<dt>-X, --dereference</dt> 
<dd>Dereference symbolic links when displaying information.</dd> 
<dt>-x, --across</dt> 
<dd>Sort the grid across, rather than downwards.</dd> 
<dt>--color=WHEN, --colour=WHEN</dt> 
<dd>When to use terminal colours (using ANSI escape code to colorize the output).</dd>
</dl>
<p>Valid settings are ‘always’, ‘automatic’ (or ‘auto’ for short), and ‘never’. When used without a value, defaults to ‘automatic’.</p>
<p>The default behavior (‘automatic’ or ‘auto’) is to colorize the output only when the standard output is connected to a real terminal. If the output of eza is redirected to a file or piped into another program, terminal colors will not be used. Setting this option to ‘always’ causes eza to always output terminal color, while ‘never’ disables the use of terminal color.</p>
<p>Manually setting this option overrides NO_COLOR environment.</p>
<dl> 
<dt>--color-scale, --colour-scale</dt> 
<dd>highlight levels of field distinctly. Use comma(,) separated list of all, age, size</dd> 
<dt>--color-scale-mode=MODE, --colour-scale-mode=MODE</dt> 
<dd>Use gradient or fixed colors in --color-scale.</dd>
</dl>
<p>Valid options are fixed or gradient. When used without a value, defaults to gradient.</p>
<dl> 
<dt>--icons=WHEN</dt> 
<dd>Display icons next to file names.</dd>
</dl>
<p>Valid settings are ‘always’, ‘automatic’ (‘auto’ for short), and ‘never’. When used without a value, defaults to ‘automatic’.</p>
<p>automatic or auto will display icons only when the standard output is connected to a real terminal. If eza is ran while in a tty, or the output of eza is either redirected to a file or piped into another program, icons will not be used. Setting this option to ‘always’ causes eza to always display icons, while ‘never’ disables the use of icons.</p>
<dl> 
<dt>--no-quotes</dt> 
<dd>Don’t quote file names with spaces.</dd> 
<dt>--short-nix</dt> 
<dd>Abbreviate Nix store hashes in file names and paths.</dd>
</dl>
<p>A path component beginning with a Nix store hash — exactly 32 characters of Nix’s base32 alphabet followed by a dash, like vlkia5wk0svsikwv50554mh06iayg2m2-source.drv — is displayed with the hash shortened to its first 8 characters and an ellipsis, painted dim so the name stands out: vlkia5wk...-source.drv. This applies to listed names, symbolic link targets, and absolute paths.</p>
<dl> 
<dt>--hyperlink=WHEN</dt> 
<dd>Display entries as hyperlinks</dd>
</dl>
<p>Valid settings are ‘always’, ‘automatic’ (‘auto’ for short), and ‘never’. When used without a value, defaults to ‘automatic’.</p>
<p>automatic or auto will display hyperlinks only when the standard output is connected to a real terminal. If eza is ran while in a tty, or the output of eza is either redirected to a file or piped into another program, hyperlinks will not be used. Setting this option to ‘always’ causes eza to always display hyperlinks, while ‘never’ disables the use of hyperlinks.</p>
<dl> 
<dt>-w, --width=COLS</dt> 
<dd>Set screen width in columns.</dd>
</dl> <h2>FILTERING AND SORTING OPTIONS</h2>
<dl> 
<dt>-a, --all</dt> 
<dd>Show hidden and “dot” files. Use this twice to also show the ‘.’ and ‘..’ directories.</dd> 
<dt>-A, --almost-all</dt> 
<dd>Equivalent to –all; included for compatibility with ls -A.</dd> 
<dt>-d, --treat-dirs-as-files</dt> 
<dd>This flag, inherited from ls, changes how eza handles directory arguments.</dd>
</dl>
<p>Instead of recursing into directories and listing their contents (the default behavior), it treats directories as regular files and lists information about the directory entry itself. This is useful when you want to see metadata about the directory (e.g., permissions, size, modification time) rather than its contents. For simply listing only directories and not files, consider using the --only-dirs (-D) option as an alternative.</p>
<dl> 
<dt>-L, --level=DEPTH</dt> 
<dd>Limit the depth of recursion.</dd> 
<dt>-r, --reverse</dt> 
<dd>Reverse the sort order.</dd> 
<dt>-s, --sort=SORT_FIELD</dt> 
<dd>Which field to sort by.</dd>
</dl>
<p>Valid sort fields are ‘name’, ‘Name’, ‘extension’, ‘Extension’, ‘size’, ‘modified’, ‘changed’, ‘accessed’, ‘created’, ‘inode’, ‘type’, and ‘none’.</p>
<p>The modified sort field has the aliases ‘date’, ‘time’, and ‘newest’, and its reverse order has the aliases ‘age’ and ‘oldest’.</p>
<p>Sort fields starting with a capital letter will sort uppercase before lowercase: ‘A’ then ‘B’ then ‘a’ then ‘b’. Fields starting with a lowercase letter will mix them: ‘A’ then ‘a’ then ‘B’ then ‘b’.</p>
<dl> 
<dt>-I, --ignore-glob=GLOBS</dt> 
<dd>Glob patterns, pipe-separated, of files to ignore.</dd> 
<dt>--git-ignore [if eza was built with git support]</dt> 
<dd>Do not list files that are ignored by Git.</dd> 
<dt>--group-directories-first</dt> 
<dd>List directories before other files.</dd> 
<dt>--group-directories-last</dt> 
<dd>List directories after other files.</dd> 
<dt>-D, --only-dirs</dt> 
<dd>List only directories, not files.</dd> 
<dt>-f, --only-files</dt> 
<dd>List only files, not directories.</dd> 
<dt>--show-symlinks</dt> 
<dd>Explicitly show symbolic links (when used with --only-files | --only-dirs)</dd> 
<dt>--no-symlinks</dt> 
<dd>Do not show symbolic links</dd>
</dl> <h2>LONG VIEW OPTIONS</h2>
<p>These options are available when running with --long (-l):</p>
<dl> 
<dt>-b, --binary</dt> 
<dd>List file sizes with binary prefixes.</dd> 
<dt>-B, --bytes</dt> 
<dd>List file sizes in bytes, without any prefixes.</dd> 
<dt>--changed</dt> 
<dd>Use the changed timestamp field.</dd> 
<dt>-g, --group</dt> 
<dd>List each file’s group.</dd> 
<dt>--smart-group</dt> 
<dd>Only show group if it has a different name from owner</dd> 
<dt>-h, --header</dt> 
<dd>Add a header row to each column.</dd> 
<dt>-H, --links</dt> 
<dd>List each file’s number of hard links.</dd> 
<dt>-i, --inode</dt> 
<dd>List each file’s inode number.</dd> 
<dt>--loc[=MODE]</dt> 
<dd>Add a language column and a lines-of-code column to the long view.</dd>
</dl>
<p>Only regular files in a recognised programming language are counted; counting is comment-aware, so the code column excludes comment and blank lines. Valid modes are ‘lines’ (the count of code lines), ‘percent’ (each file’s share of the code in the whole tree), and ‘both’ (the default). In percent and both modes the denominator is the total code across the recursed tree, or the git repository if one is present.</p>
<dl> 
<dt>-m, --modified</dt> 
<dd>Use the modified timestamp field.</dd> 
<dt>-M, --mounts</dt> 
<dd>Show mount details (Linux and Mac only)</dd> 
<dt>-n, --numeric</dt> 
<dd>List numeric user and group IDs.</dd> 
<dt>-O, --flags</dt> 
<dd>List file flags on Mac and BSD systems and file attributes on Windows systems. By default, Windows attributes are displayed in a long form. To display in attributes as single character set the environment variable EZA_WINDOWS_ATTRIBUTES=short. On BSD systems see chflags(1) for a list of file flags and their meanings.</dd> 
<dt>-S, --blocksize</dt> 
<dd>List each file’s size of allocated file system blocks.</dd> 
<dt>-t, --time=WORD</dt> 
<dd>Which timestamp field to list.</dd>
</dl>
<p>Valid timestamp fields are ‘modified’, ‘changed’, ‘accessed’, and ‘created’.</p>
<dl> 
<dt>--time-style=STYLE</dt> 
<dd>How to format timestamps.</dd>
</dl>
<p>Valid timestamp styles are ‘default’, ‘iso’, ‘long-iso’, ‘full-iso’, ‘relative’, or a custom style ‘+&lt;FORMAT&gt;’ (e.g., ‘+%Y-%m-%d %H:%M’ =&gt; ‘2023-09-30 13:00’).</p>
<p>&lt;FORMAT&gt; should be a chrono format string. For details on the chrono format syntax, please read: https://docs.rs/chrono/latest/chrono/format/strftime/index.html .</p>
<p>Alternatively, &lt;FORMAT&gt; can be a two line string, the first line will be used for non-recent files and the second for recent files. E.g., if &lt;FORMAT&gt; is “%Y-%m-%d %H&lt;newline&gt;--%m-%d %H:%M”, non-recent files =&gt; “2022-12-30 13”, recent files =&gt; “--09-30 13:34”.</p>
<dl> 
<dt>--total-size</dt> 
<dd>Show recursive directory size (unix only).</dd> 
<dt>-u, --accessed</dt> 
<dd>Use the accessed timestamp field.</dd> 
<dt>-U, --created</dt> 
<dd>Use the created timestamp field.</dd> 
<dt>--no-permissions</dt> 
<dd>Suppress the permissions field.</dd> 
<dt>-o, --octal-permissions</dt> 
<dd>List each file’s permissions in octal format.</dd> 
<dt>--no-filesize</dt> 
<dd>Suppress the file size field.</dd> 
<dt>--no-user</dt> 
<dd>Suppress the user field.</dd> 
<dt>--no-time</dt> 
<dd>Suppress the time field.</dd> 
<dt>--stdin</dt> 
<dd>When you wish to pipe directories to eza/read from stdin. Separate one per line or define custom separation char in EZA_STDIN_SEPARATOR env variable.</dd> 
<dt>-@, --extended</dt> 
<dd>List each file’s extended attributes and sizes.</dd> 
<dt>-Z, --context</dt> 
<dd>List each file’s security context.</dd> 
<dt>--git [if eza was built with git support]</dt> 
<dd>List each file’s Git status, if tracked. This adds a two-character column indicating the staged and unstaged statuses respectively. The status character can be ‘-’ for not modified, ‘M’ for a modified file, ‘N’ for a new file, ‘D’ for deleted, ‘R’ for renamed, ‘T’ for type-change, ‘I’ for ignored, and ‘U’ for conflicted. Directories will be shown to have the status of their contents, which is how ‘deleted’ is possible if a directory contains a file that has a certain status, it will be shown to have that status.</dd> 
<dt>--git-repos [if eza was built with git support]</dt> 
<dd>List each directory’s Git status, if tracked. Symbols shown are |= clean, += dirty, and ~= for unknown.</dd> 
<dt>--git-repos-no-status [if eza was built with git support]</dt> 
<dd>List if a directory is a Git repository, but not its status. All Git repository directories will be shown as (themed) - without status indicated.</dd> 
<dt>--no-git</dt> 
<dd>Don’t show Git status (always overrides --git, --git-repos, --git-repos-no-status)</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>If an environment variable prefixed with EZA_ is not set, for backward compatibility, it will default to its counterpart starting with EXA_.</p>
<p>eza responds to the following environment variables:</p> <h3>COLUMNS</h3>
<p>Overrides the width of the terminal, in characters, however, -w takes precedence.</p>
<p>For example, ‘COLUMNS=80 eza’ will show a grid view with a maximum width of 80 characters.</p>
<p>This option won’t do anything when eza’s output doesn’t wrap, such as when using the --long view.</p> <h3>EZA_STRICT</h3>
<p>Enables <i>strict mode</i>, which will make eza error when two command-line options are incompatible.</p>
<p>Usually, options can override each other going right-to-left on the command line, so that eza can be given aliases: creating an alias ‘eza=eza --sort=ext’ then running ‘eza --sort=size’ with that alias will run ‘eza --sort=ext --sort=size’, and the sorting specified by the user will override the sorting specified by the alias.</p>
<p>In strict mode, the two options will not co-operate, and eza will error.</p>
<p>This option is intended for use with automated scripts and other situations where you want to be certain you’re typing in the right command.</p> <h3>EZA_GRID_ROWS</h3>
<p>Limits the grid-details view (‘eza --grid --long’) so it’s only activated when at least the given number of rows of output would be generated.</p>
<p>With widescreen displays, it’s possible for the grid to look very wide and sparse, on just one or two lines with none of the columns lining up. By specifying a minimum number of rows, you can only use the view if it’s going to be worth using.</p> <h3>EZA_ICON_SPACING</h3>
<p>Specifies the number of spaces to print between an icon (see the ‘--icons’ option) and its file name.</p>
<p>Different terminals display icons differently, as they usually take up more than one character width on screen, so there’s no “standard” number of spaces that eza can use to separate an icon from text. One space may place the icon too close to the text, and two spaces may place it too far away. So the choice is left up to the user to configure depending on their terminal emulator.</p> <h3>NO_COLOR</h3>
<p>Disables colours in the output (regardless of its value). Can be overridden by --color option.</p>
<p>See https://no-color.org/ for details.</p> <h3>LS_COLORS, EZA_COLORS</h3>
<p>Specifies the colour scheme used to highlight files based on their name and kind, as well as highlighting metadata and parts of the UI.</p>
<p>For more information on the format of these environment variables, see the eza_colors.5.md manual page.</p> <h3>EZA_OVERRIDE_GIT</h3>
<p>Overrides any --git or --git-repos argument</p> <h3>EZA_MIN_LUMINANCE</h3>
<p>Specifies the minimum luminance to use when color-scale is active. It’s value can be between -100 to 100.</p> <h3>EZA_ICONS_AUTO</h3>
<p>If set, automates the same behavior as using --icons or --icons=auto. Useful for if you always want to have icons enabled.</p>
<p>Any explicit use of the --icons=WHEN flag overrides this behavior.</p> <h3>EZA_STDIN_SEPARATOR</h3>
<p>Specifies the separator to use when file names are piped from stdin. Defaults to newline.</p> <h3>EZA_CONFIG_DIR</h3>
<p>Specifies the directory where eza will look for its configuration and theme files. Defaults to $XDG_CONFIG_HOME/eza or $HOME/.config/eza if XDG_CONFIG_HOME is not set.</p> <h2>EXIT STATUSES</h2>
<dl> 
<dt>0</dt> 
<dd>If everything goes OK.</dd> 
<dt>1</dt> 
<dd>If there was an I/O error during operation.</dd> 
<dt>3</dt> 
<dd>If there was a problem with the command-line arguments.</dd> 
<dt>13</dt> 
<dd>If permission is denied to access a path.</dd>
</dl> <h2>AUTHOR</h2>
<p>eza is maintained by Christina Sørensen and many other contributors.</p>
<p><b>Source code:</b> https://github.com/eza-community/eza</p>
<p><b>Contributors:</b> https://github.com/eza-community/eza/graphs/contributors</p>
<p>Our infinite thanks to Benjamin ‘ogham’ Sago and all the other contributors of exa, from which eza was forked.</p> <h2>SEE ALSO</h2>
<ul> <li><b>eza_colors</b>(5)</li> <li><b>eza_colors-explanation</b>(5)</li>
</ul>
