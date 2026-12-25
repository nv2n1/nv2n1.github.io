---

title: "tree(1)"
name: "tree"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tree/"
description: "tree – list contents of directories in a tree-like format."
---

<p>tree – list contents of directories in a tree-like format.</p> <h2>SYNOPSIS</h2>
<pre><code>tree [-acdfghilnpqrstuvxACDFJQNSUX] [-L
    level [-R]] [-H [-]baseHREF] [-T
    title] [-o filename] [-P pattern]
    [-I pattern] [--gitignore]
    [--gitfile[=]file] [--matchdirs]
    [--metafirst] [--ignore-case] [--nolinks]
    [--hintro[=]file]
    [--houtro[=]file] [--inodes] [--device]
    [--sort[=]name] [--dirsfirst]
    [--filesfirst] [--filelimit[=]#] [--si]
    [--du] [--prune] [--charset[=]X]
    [--timefmt[=]format] [--fromfile]
    [--fromtabfile] [--fflinks] [--info]
    [--infofile[=]file] [--noreport]
    [--hyperlink] [--scheme[=]schema]
    [--authority[=]hostname] [--opt-toggle]
    [--acl] [--selinux] [--condense]
    [--compress[=]#] [--version] [--help]
    [--] [directory ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Tree</i> is a recursive directory listing program that produces a depth indented listing of files, which is colorized ala <i>dircolors</i> if the <b>LS_COLORS</b> environment variable is set and output is to tty. With no arguments, <i>tree</i> lists the files in the current directory. When directory arguments are given, <i>tree</i> lists all the files and/or directories found in the given directories each in turn. Upon completion of listing all files/directories found, <i>tree</i> returns the total number of files and/or directories listed.</p>
<p>By default, when a symbolic link is encountered, the path that the symbolic link refers to is printed after the name of the link in the format:</p>
<p> <br/> name -&gt; real-path</p>
<p>If the `<b>-l</b>' option is given and the symbolic link refers to an actual directory, then <i>tree</i> will follow the path of the symbolic link as if it were a real directory.</p>
 <h2>OPTIONS</h2>
<p><i>Tree</i> understands the following command line switches:</p>
 <h2>LISTING OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>All files are printed. By default tree does not print hidden files (those beginning with a dot `.'). In no event does tree print the file system constructs `.' (current directory) and `..' (previous directory).</dd> 
<dt><b>-d</b></dt> 
<dd>List directories only.</dd> 
<dt><b>-l</b></dt> 
<dd>Follows symbolic links if they point to directories, as if they were directories. Symbolic links that will result in recursion are avoided when detected.</dd> 
<dt><b>-f</b></dt> 
<dd>Prints the full path prefix for each file.</dd> 
<dt><b>-x</b></dt> 
<dd>Stay on the current file-system only. Ala <b>find </b><i>-xdev</i><b>.</b></dd> 
<dt><b>-L <i>level</i></b></dt> 
<dd>Max display depth of the directory tree.</dd> 
<dt><b>-R</b></dt> 
<dd>Recursively cross down the tree each <i>level</i> directories (see <b>-L</b> option), and at each level outputting to a file named <b>00Tree.html</b> (ala <b>-o</b>).</dd> 
<dt><b>-P <i>pattern</i></b></dt> 
<dd>List only those files that match the wild-card <i>pattern</i>. You may have multiple -P options. Note: you must use the <i>-a</i> option to also consider those files beginning with a dot `.' for matching. Valid wildcard operators are `*' (any zero or more characters), `**` (any zero or more characters as well as null /'s, i.e. /**/ may match a single /), `?' (any single character), `[...]' (any single character listed between brackets (optional - (dash) for character range may be used: ex: [A-Z]), and `[^...]' (any single character not listed in brackets) and `|' separates alternate patterns. A '/' at the end of the pattern matches directories, but not files.</dd> 
<dt><b>-I <i>pattern</i></b></dt> 
<dd>Do not list those files or directories that match the wild-card <i>pattern</i>. You may have multiple -I options. See <i>-P</i> above for information on wildcard patterns.</dd> 
<dt><b>--gitignore</b></dt> 
<dd>Uses git <b>.gitignore</b> files for filtering files and directories. Also attempts to walk up the directory tree from the given path(s) searching for <b>.gitignore</b> files as it goes, stopping at <b>/</b> or a directory containing a <b>.git</b> directory. If a <b>.git</b> directory is found it will add the <b>.git/info/exclude</b> file as well. Also uses <b>$GIT_DIR/info/exclude</b> if present.</dd> 
<dt><b>--gitfile[<b>=</b>]<i>file</i></b></dt> 
<dd>Use <i>file</i> explicitly as a gitignore file.</dd> 
<dt><b>--ignore-case</b></dt> 
<dd>If a match pattern is specified by the <b>-P</b> or <b>-I</b> option, this will cause the pattern to match without regard to the case of each letter.</dd> 
<dt><b>--matchdirs</b></dt> 
<dd>If a match pattern is specified by the <b>-P</b> option, this will cause the pattern to be applied to directory names (in addition to filenames). In the event of a match on the directory name, matching is disabled for the directory's contents. If the <b>--prune</b> option is used, empty folders that match the pattern will not be pruned.</dd> 
<dt><b>--metafirst</b></dt> 
<dd>Print the meta-data information at the beginning of the line rather than after the indentation lines.</dd> 
<dt><b>--prune</b></dt> 
<dd>Makes tree prune empty directories from the output, useful when used in conjunction with <b>-P</b> or <b>-I</b>. See <b>BUGS AND NOTES</b> below for more information on this option.</dd> 
<dt><b>--info</b></dt> 
<dd>Prints file comments found in .info files. See <b>.INFO FILES</b> below for more information on the format of .info files.</dd> 
<dt><b>--infofile[<b>=</b>]<i>file</i></b></dt> 
<dd>Use <i>file</i> explicitly as a info file.</dd> 
<dt><b>--noreport</b></dt> 
<dd>Omits printing of the file and directory report at the end of the tree listing.</dd> 
<dt><b>--charset[<b>=</b>]<i>charset</i></b></dt> 
<dd>Set the character set to use when outputting HTML and for line drawing.</dd> 
<dt><b>--filelimit[<b>=</b>]<i>#</i></b></dt> 
<dd>Do not descend directories that contain more than <i>#</i> entries.</dd> 
<dt><b>--condense</b></dt> 
<dd>Condenses the output of directory 'singletons' -- directories that themselves only contain a single directory, onto a single line and does so recursively. Note that any meta-information printed will be for the first directory shown.</dd> 
<dt><b>-o <i>filename</i></b></dt> 
<dd>Send output to <i>filename</i>.</dd>
</dl> <h2>FILE OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>Print non-printable characters in filenames as question marks instead of the default.</dd> 
<dt><b>-N</b></dt> 
<dd>Print non-printable characters as is instead of as escaped octal numbers.</dd> 
<dt><b>-Q</b></dt> 
<dd>Quote the names of files in double quotes.</dd> 
<dt><b>-p</b></dt> 
<dd>Print the file type and permissions for each file (as per ls -l).</dd> 
<dt><b>-u</b></dt> 
<dd>Print the username, or UID # if no username is available, of the file.</dd> 
<dt><b>-g</b></dt> 
<dd>Print the group name, or GID # if no group name is available, of the file.</dd> 
<dt><b>-s</b></dt> 
<dd>Print the size of each file in bytes along with the name.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the size of each file but in a more human readable way, e.g. appending a size letter for kilobytes (K), megabytes (M), gigabytes (G), terabytes (T), petabytes (P) and exabytes (E).</dd> 
<dt><b>--si</b></dt> 
<dd>Like <b>-h</b> but use SI units (powers of 1000) instead.</dd> 
<dt><b>--du</b></dt> 
<dd>For each directory report its size as the accumulation of sizes of all its files and sub-directories (and their files, and so on). The total amount of used space is also given in the final report (like the 'du -c' command.) This option requires tree to read the entire directory tree before emitting it, see <b>BUGS AND NOTES</b> below. Implies <b>-s</b>.</dd> 
<dt><b>-D</b></dt> 
<dd>Print the date of the last modification time or if <b>-c</b> is used, the last status change time for the file listed.</dd> 
<dt><b>--timefmt[<b>=</b>]<i>format</i></b></dt> 
<dd>Prints (implies -D) and formats the date according to the format string which uses the <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) syntax.</dd> 
<dt><b>-F</b></dt> 
<dd>Append a `/' for directories, a `=' for socket files, a `*' for executable files, a `&gt;' for doors (Solaris) and a `|' for FIFO's, as per ls -F</dd> 
<dt><b>--inodes</b></dt> 
<dd>Prints the inode number of the file or directory</dd> 
<dt><b>--device</b></dt> 
<dd>Prints the device number to which the file or directory belongs</dd> 
<dt><b>--acl (Linux only)</b></dt> 
<dd>Prints the permissions, and if an ACL is present on the file appends + to the list of permissions. Implies the <b>-p</b> option.</dd> 
<dt><b>--selinux (Linux only)</b></dt> 
<dd>Prints the SELinux label for a file if one is present for it.</dd>
</dl> <h2>SORTING OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Sort the output by version.</dd> 
<dt><b>-t</b></dt> 
<dd>Sort the output by last modification time instead of alphabetically.</dd> 
<dt><b>-c</b></dt> 
<dd>Sort the output by last status change instead of alphabetically. Modifies the <b>-D</b> option (if used) to print the last status change instead of modification time.</dd> 
<dt><b>-U</b></dt> 
<dd>Do not sort. Lists files in directory order. Disables <b>--dirsfirst</b>.</dd> 
<dt><b>-r</b></dt> 
<dd>Sort the output in reverse order. This is a meta-sort that alters the above sorts. This option is disabled when <b>-U</b> is used.</dd> 
<dt><b>--dirsfirst</b></dt> 
<dd>List directories before files. This is a meta-sort that alters the above sorts. This option is disabled when <b>-U</b> is used.</dd> 
<dt><b>--filesfirst</b></dt> 
<dd>List files before directories. This is a meta-sort that alters the above sorts. This option is disabled when <b>-U</b> is used.</dd> 
<dt><b>--sort[<b>=</b>]<i>type</i></b></dt> 
<dd>Sort the output by <i>type</i> instead of name. Possible values are: <b>ctime</b> (<b>-c</b>), <b>mtime</b> (<b>-t</b><b>), </b><b>size</b>, <b>version</b> (<b>-v</b>) or <b>none</b> (<b>-U</b>).  </dd>
</dl> <h2>GRAPHICS OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Makes tree not print the indentation lines, useful when used in conjunction with the <b>-f</b> option. Also removes as much whitespace as possible when used with the <b>-J</b> or <b>-X</b> options.</dd> 
<dt><b>-A</b></dt> 
<dd>Turn on ANSI line graphics hack when printing the indentation lines. This option is now equivalent to `<b>--charset=ANSI</b>`.</dd> 
<dt><b>-S</b></dt> 
<dd>Turn on CP437 line graphics (useful when using Linux console mode fonts). This option is now equivalent to `<b>--charset=IBM437</b>' and may eventually be depreciated.</dd> 
<dt><b>-n</b></dt> 
<dd>Turn colorization off always, over-ridden by the <b>-C</b> option, however overrides CLICOLOR_FORCE if present.</dd> 
<dt><b>-C</b></dt> 
<dd>Turn colorization on always, using built-in color defaults if the LS_COLORS or TREE_COLORS environment variables are not set. Useful to colorize output to a pipe.</dd> 
<dt><b>--compress[<b>=</b>]<i>#</i></b></dt> 
<dd>Compresses the indentation lines. The argument may be a positive number from 1 (normal) to 3 (a single character) or -1 to -3 which removes the additional space at each indentation level. Greater compression levels turn off indentation lines (i.e. <b>-i</b>).</dd>
</dl> <h2>XML/JSON/HTML/HYPERLINKS OPTIONS</h2>
<dl> 
<dt><b>-X</b></dt> 
<dd>Turn on XML output. Outputs the directory tree as an XML formatted file.</dd> 
<dt><b>-J</b></dt> 
<dd>Turn on JSON output. Outputs the directory tree as a JSON formatted array.</dd> 
<dt><b>-H [-]<i>baseHREF</i></b></dt> 
<dd>Turn on HTML output, including HTTP references. Useful for ftp sites. <i>baseHREF</i> gives the base ftp location when using HTML output. That is, the local directory may be `/local/ftp/pub', but it must be referenced as `ftp://hostname.organization.domain/pub' (<i>baseHREF</i> should be `ftp://hostname.organization.domain'). If <i>baseHREF</i> begins with a dash (<b>-</b>), then the dash is removed and indicates that tree should remove the first directory name from the href URL. Hint: don't use ANSI lines with this option, and don't give more than one directory in the directory list. If you wish to use colors via CSS style-sheet, use the -C option in addition to this option to force color output.</dd> 
<dt><b>--hintro[<b>=</b>]<i>file</i></b></dt> 
<dd>Use <i>file</i> as the HTML intro in place of the default one. Use an empty file or <i>/dev/null</i> to eliminate the intro altogether.</dd> 
<dt><b>--houtro[<b>=</b>]<i>file</i></b></dt> 
<dd>Use <i>file</i> as the HTML outro in place of the default one. Use an empty file or <i>/dev/null</i> to eliminate the outro altogether.</dd> 
<dt><b>-T <i>title</i></b></dt> 
<dd>Sets the title and H1 header string in HTML output mode.</dd> 
<dt><b>--nolinks</b></dt> 
<dd>Turns off hyperlinks in HTML output.</dd> 
<dt><b>--hyperlink</b></dt> 
<dd>Enable OSC 8 terminal hyperlinks for terminals that support them. See <b>BUGS</b> <b>AND NOTES</b> below.</dd> 
<dt><b>--scheme[<b>=</b>]<i>schema</i></b></dt> 
<dd>Sets the schema used in the OSC 8 hyperlinks. The default schema is '<b>file://</b>'. If the schema omits the colon (:), then <b>://</b> will be appended to the schema.</dd> 
<dt><b>--authority[<b>=</b>]<i>hostname|authority</i></b></dt> 
<dd>Sets the authority (hostname) to use for the OSC 8 hyperlinks. By default the local hostname of the machine as returned by gethostname() is used as the authority. A dot (<b>.</b>) or a set of &quot;&quot;'s, sans '=', (i.e. the empty string) can be used to indicate a null authority.</dd>
</dl> <h2>INPUT OPTIONS</h2>
<dl> 
<dt><b>--fromfile</b></dt> 
<dd>Reads a directory listing from a file rather than the file-system. Paths provided on the command line are files to read from rather than directories to search. The dot (.) directory indicates that tree should read paths from standard input. NOTE: this is only suitable for reading the output of a program such as find, not 'tree -fi' as symlinks are not distinguished from files that simply contain ' -&gt; ' as part of the filename unless the <b>--fflinks</b> option is used.</dd> 
<dt><b>--fromtabfile</b></dt> 
<dd>Like <b>--fromfile</b>, tree reads a directory tree from a text file where the files are tab indented in a tree like format to indicate the directory nesting level.</dd> 
<dt><b>--fflinks</b></dt> 
<dd>Processes symbolic link information found in a file, as from the output of <b>'tree -fi --noreport'</b>. Only the first occurrence of the string <b>' -&gt; '</b> is used to denote the separation of the filename from the link.</dd>
</dl> <h2>MISC OPTIONS</h2>
<dl> 
<dt><b>--opt-toggle</b></dt> 
<dd>Enables option &quot;toggling&quot;. Turns on the ability to toggle options such as -a, -h, etc. Useful to add to an alias when you wish to disable options enabled in the alias.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs a verbose usage listing.</dd> 
<dt><b>--version</b></dt> 
<dd>Outputs the version of tree.</dd> 
<dt><b>--</b></dt> 
<dd>Option processing terminator. No further options will be processed after this.</dd>
</dl> <h2>.INFO FILES</h2>
<p><b>.info</b> files are similar to .gitignore files, if a .info file is found while scanning a directory it is read and added to a stack of .info information. Each file is composed of comments (lines starting with hash marks (#),) or wild-card patterns which may match a file relative to the directory the .info file is found in. If a file should match a pattern, the tab indented comment that follows the pattern is used as the file comment. A comment is terminated by a non-tab indented line. Multiple patterns, each to a line, may share the same comment.</p>
 <h2>FILES</h2>
<p><b>/etc/DIR_COLORS</b>		System color database. <br/> <b>~/.dircolors</b>			Users color database. <br/> <b>.gitignore</b>			Git exclusion file <br/> <b>$GIT_DIR/info/exclude</b>	Global git file exclusion list <br/> <b>.info</b>				File comment file <br/> <b>/usr/share/finfo/global_info</b>	Global file comment file</p>

 <h2>ENVIRONMENT</h2>
<p><b>LS_COLORS</b>		Color information created by dircolors <br/> <b>TREE_COLORS</b>	Uses this for color information over LS_COLORS if it is set. <br/> <b>TREE_CHARSET</b>	Character set for tree to use in HTML mode. <br/> <b>CLICOLOR</b>		Enables colorization even if TREE_COLORS or LS_COLORS is not set. <br/> <b>CLICOLOR_FORCE</b>	Always enables colorization (effectively -C) <br/> <b>NO_COLOR</b>		Disable colorization (effectively -n) (see <b>https://no-color.org/</b>) <br/> <b>LC_CTYPE</b>		Locale for filename output. <br/> <b>LC_TIME</b>		Locale for timefmt output, see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). <br/> <b>TZ</b>			Timezone for timefmt output, see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). <br/> <b>STDDATA_FD</b>	Enable the stddata feature, optionally set descriptor to use.</p>
 <h2>AUTHOR</h2>
<p>Steve Baker (Steve.Baker.llc@gmail.com) <br/> HTML output hacked by Francesc Rocher (rocher@econ.udg.es) <br/> Charsets and OS/2 support by Kyosuke Tokoro (NBG01720@nifty.ne.jp)</p>
 <h2>BUGS AND NOTES</h2>
<p>Tree does not prune &quot;empty&quot; directories when the -P and -I options are used by default. Use the --prune option.</p>
<p>The -h and --si options round to the nearest whole number unlike the ls implementations which rounds up always.</p>
<p>Pruning files and directories with the -I, -P and --filelimit options will lead to incorrect file/directory count reports.</p>
<p>The --prune and --du options cause tree to accumulate the entire tree in memory before emitting it. For large directory trees this can cause a significant delay in output and the use of large amounts of memory.</p>
<p>The timefmt expansion buffer is limited to a ridiculously large 255 characters. Output of time strings longer than this will be undefined, but are guaranteed to not exceed 255 characters.</p>
<p>XML/JSON trees are not colored, which is a bit of a shame. The jq utility can colorize the JSON however, just not the filenames by file-type ala LS_COLORS.</p>
<p>OSC 8 hyperlinks may be poorly supported by your terminal. For my version of Konsole it is necessary to set the schema to file: (no //) and use a null authority. It may also be necessary to spend 3.5 hours finding the option to turn on hyperlinks.</p>
<p>Probably more.</p>
<p>As of version 2.0.0, in Linux, tree will attempt to automatically output a compact JSON tree on file descriptor 3 (what I call stddata,) if present and the environment variable STDDATA_FD is defined or set to a positive non-zero file descriptor value to use to output on. It is hoped that some day a better Linux/Unix shell may take advantage of this feature, though BSON would probably be a better format for this.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1), <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-du/">du</a></b>(1), <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)</p>
