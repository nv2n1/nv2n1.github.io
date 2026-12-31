---

title: "gtags(1)"
name: "gtags"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtags/"
description: "gtags – create tag files for global"
---

<p>gtags – create tag files for global</p> <h2>SYNOPSIS</h2>
<pre><code>gtags [-ciIOqvw][-C dir][-d tag-file][-f file][dbpath]</code></pre><h2>DESCRIPTION</h2>
<p><b>Gtags</b> is used to create tag files for <b><a href="/docs/linux/man/1-global/">global</a></b>(1).</p>
<p><b>Gtags</b> recursively collects source files under the current directory, picks up symbols and writes the cross-reference data into the tag files (´GTAGS´, ´GRTAGS´ and ´GPATH´).</p>
<p>By default, <b>gtags</b> picks up C, Yacc, assembly language, Java, C++ and PHP source files. Files whose names end in ´.c´, ´.h´ are assumed to be C source files. Files whose names end in ´.y´ are assumed to be Yacc source files. Files whose names end in ´.s´, ´.S´ are assumed to be assembly language source files. Files whose names end in ´.java´ are assumed to be Java source files. Files whose names end in ´.c++´, ´.cc´, ´.hh´, ´.cpp´, ´.cxx´, ´.hxx´, ´.hpp´, ´.C´, ´.H´ are assumed to be C++ source files. Files whose names end in ´.php´, ´.php3´, ´.phtml´ are assumed to be PHP source files. Other files are assumed to be text files. Gtags does not treat binary files.</p>
<p>If ´gtags.files´ exists in the current directory or a file is specified by the <b>-f</b> option, target files are limited by it. Lines starting with ´. ´ are comments.</p> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--accept-dotfiles</b></dt> 
<dd>Accept files and directories whose names begin with a dot. By default, <b>gtags</b> ignores them.</dd> 
<dt><b>-c</b>, <b>--compact</b></dt> 
<dd>Make ´GTAGS´ in compact format. This option does not influence ´GRTAGS´, because that is always made in compact format.</dd> 
<dt><b>-C</b>, <b>--directory</b> <i>dir</i></dt> 
<dd>Change the directory before doing all the work including parameter analysis. This option is ignored in <b>GTAGS_OPTIONS</b>. Please specify it on the command line directly.</dd> 
<dt><b>--config</b>[=<i>name</i>]</dt> 
<dd>Print the value of config variable <i>name</i>. If <i>name</i> is not specified then print all names and values. Additionally, you can refer to the directory name where the system is installed as read only variables: <b>bindir</b>, <b>libdir</b>, <b>datadir</b>, <b>localstatedir</b> and <b>sysconfdir</b>.</dd> 
<dt><b>-d</b>, <b>--dump</b> <i>tag-file</i></dt> 
<dd>Dump a tag file as text to the standard output. Output format is ´key&lt;tab&gt;data'. This is for debugging.</dd> 
<dt><b>--explain</b></dt> 
<dd>Explain handling files.</dd> 
<dt><b>-f</b>, <b>--file</b> <i>file</i></dt> 
<dd>Give a list of candidates of target files. Files which are not on the list are ignored. The argument <i>file</i> can be set to ´-´ to accept a list of files from the standard input. File names must be separated by newline. To make the list you may use <b><a href="/docs/linux/man/1-find/">find</a></b>(1), which has rich options for selecting files.</dd> 
<dt><b>--gtagsconf</b> <i>file</i></dt> 
<dd>Set environment variable <b>GTAGSCONF</b> to <i>file</i>.</dd> 
<dt><b>--gtagslabel</b> <i>label</i></dt> 
<dd>Set environment variable <b>GTAGSLABEL</b> to <i>label</i>.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a usage message.</dd> 
<dt><b>-I</b>, <b>--idutils</b></dt> 
<dd>In addition to tag files, make ID database for <b>idutils</b>(1).</dd> 
<dt><b>-i</b>, <b>--incremental</b></dt> 
<dd>Update tag files incrementally. It's better to use <b><a href="/docs/linux/man/1-global/">global</a></b>(1) with the <b>-u</b> command.</dd> 
<dt><b>-O</b>, <b>--objdir</b></dt> 
<dd>Use BSD-style obj directory as the location of tag files. If <b>GTAGSOBJDIRPREFIX</b> is set and ´$GTAGSOBJDIRPREFIX´ directory exists, <b>gtags</b> creates ´$GTAGSOBJDIRPREFIX/&lt;current directory&gt;´ directory and makes tag files in it. Though you can use <b>MAKEOBJDIRPREFIX</b> instead of <b>GTAGSOBJDIRPREFIX</b>, it is deprecated. If <i>dbpath</i> is specified, this option is ignored.</dd> 
<dt><b>--single-update</b> <i>file</i></dt> 
<dd>Update tag files for a single file. It is considered that <i>file</i> was added, updated or deleted, and there is no change in other files. This option implies the <b>-i</b> option.</dd> 
<dt><b>--skip-unreadable</b></dt> 
<dd>Skip unreadable files.</dd> 
<dt><b>--skip-symlink</b> [=<i>type</i>]</dt> 
<dd>Skip symbolic links. If <i>type</i> is 'f' then skip only symbolic links for file, else if 'd' then skip only symbolic links for directory. The default value of <i>type</i> is 'a' (all symbolic links).</dd> 
<dt><b>--sqlite3</b></dt> 
<dd>Use Sqlite 3 API to make tag files. By default, BSD/DB 1.85 API is used. To use this option, you need to invoke configure script with <b>--with-sqlite3</b> in the build phase.</dd> 
<dt><b>--statistics</b></dt> 
<dd>Print statistics information.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet mode.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version number.</dd> 
<dt><b>-w</b>, <b>--warning</b></dt> 
<dd>Print warning messages.</dd> 
<dt><i>dbpath</i></dt> 
<dd>The directory in which tag files are generated. The default is the current directory.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ ls -F
Makefile      src/    lib/
$ gtags -v
$ global -x main
main              10 src/main.c  main (argc, argv) {</pre> <h2>FILES</h2>
<dl> 
<dt>´GTAGS´</dt> 
<dd>Tag file for definitions.</dd> 
<dt>´GRTAGS´</dt> 
<dd>Tag file for references.</dd> 
<dt>´GPATH´</dt> 
<dd>Tag file for source files.</dd> 
<dt>´gtags.conf´, ´$HOME/.globalrc´</dt> 
<dd>Configuration data for GNU Global. See <b>gtags.conf</b>(5).</dd> 
<dt>´gtags.files´</dt> 
<dd>The list of candidates of target files.</dd> 
<dt>´.notfunction´</dt> 
<dd>The list of symbols which is not a definition. If this file exists in the project root directory, <b>gtags</b> does not regard the symbols listed in this file as definitions. Lines starting with ';' are comment lines.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>gtags</b>:</p>
<dl> 
<dt><b>GTAGSCACHE</b></dt> 
<dd>The size of the B-tree cache. The default is 50000000 (bytes).</dd> 
<dt><b>GTAGSCONF</b></dt> 
<dd>Configuration file.</dd> 
<dt><b>GTAGSFORCECPP</b></dt> 
<dd>If this variable is set, each file whose suffix is ´.h´ is forcibly parsed by the built-in C++ parser. Do not set this variable if you are using plug-in parsers. This variable and the built-in C++ parser are deprecated.</dd> 
<dt><b>GTAGSFORCEENDBLOCK</b></dt> 
<dd>If this variable is set, each } at the first column brings end of block of 0 level.</dd> 
<dt><b>GTAGSLABEL</b></dt> 
<dd>Configuration label. The default is ´default´.</dd> 
<dt><b>GTAGSLOGGING</b></dt> 
<dd>If this variable is set, ´$GTAGSLOGGING´ is used as the path name of a log file. There is no default value.</dd> 
<dt><b>GTAGS_COMMANDLINE</b></dt> 
<dd>This variable can only be referenced from the hook (see gtags_hook). <b>Gtags</b> sets its own effective command line to this variable before calling the hook. Each argument is separated by whitespace, and real whitespace is represented as '%20'. This is read only.</dd> 
<dt><b>GTAGS_OPTIONS</b></dt> 
<dd>The value of this variable is inserted in the head of arguments.</dd> 
<dt><b>GTAGSOBJDIR</b></dt> 
<dd>If this variable is set, it is used as the name of BSD-style objdir. The default is ´obj´. Though you can use <b>MAKEOBJDIR</b> instead of <b>GTAGSOBJDIR</b>, it is deprecated.</dd> 
<dt><b>GTAGSOBJDIRPREFIX</b></dt> 
<dd>If this variable is set, it is used as the prefix of BSD-style objdir. The default is ´/usr/obj´. Though you can use <b>MAKEOBJDIRPREFIX</b> instead of <b>GTAGSOBJDIRPREFIX</b>, it is deprecated.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>The location used to stored temporary files. The default is ´/tmp´.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The following configuration variables affect the execution of <b>gtags</b>. You can see the default value for each variable with the <b>--config</b> option.</p>
<dl> 
<dt>gtags_parser (comma separated list)</dt> 
<dd>Specify the mapping of language names and plug-in parsers. Each part delimited by the comma consists of a language name, a colon, the shared object path, an optional colon followed by a function name. If the function name is not specified, 'parser' is assumed. As a special exception, <b>gtags</b> collects values from multiple gtags_parser variables. For these mappings, the first match is adopted.</dd> 
<dt>gtags_hook (command line)</dt> 
<dd>Specify a command line which should be executed at the beginning of <b>gtags</b> after loading configuration file. You can use this hook to update ´gtags.files´ dynamically. &quot;./&quot; in it always means the project root directory, since <b>gtags</b> is always invoked there. <p>This hook is ignored when the following options are specified: --version, --help, --config, --dump.</p> </dd> 
<dt>icase_path (boolean)</dt> 
<dd>Ignore case distinctions in the path. Suffixes check is affected by this capability.</dd> 
<dt>langmap (comma separated list)</dt> 
<dd>Language mapping. Each comma-separated map consists of a language name, a colon, and a list of file extensions. You can specify a glob pattern surrounded by parentheses instead of an extension for the files without extensions (e.g. Make:([Mm]akefile).mak.mk). As a special exception, <b>gtags</b> collects values from multiple langmap variables. For these mappings, the first match is adopted. Default mapping is: <br/> ´c:.c.h,yacc:.y,asm:.s.S,java:.java,cpp:.c++.cc.hh.cpp.cxx.hxx.hpp.C.H,php:.php.php3.phtml´.</dd> 
<dt>skip (comma separated list)</dt> 
<dd><b>Gtags</b> skips files and directories which are given in this list. As a special exception, <b>gtags</b> collects values from multiple skip variables. If the value ends with ´/´, it is assumed as a directory and <b>gtags</b> skips all files under it. The value may include glob patterns (*, ?, [...], [!...], [^...]). <p>If the value starts with ´/´, it is assumed a relative path name from the root directory of the project. You cannot use glob patterns for a path name. However, this direction is out-of-date, and is not recommended. Instead, you can use <b>-f</b> option which can be combined with <b><a href="/docs/linux/man/1-find/">find</a></b>(1). Since <b><a href="/docs/linux/man/1-find/">find</a></b>(1) has rich options to select files, you can do everything. Additionally, this technique can also be applied to any other tagging systems like <b><a href="/docs/linux/man/1-ctags/">ctags</a></b>(1), <b><a href="/docs/linux/man/1-cscope/">cscope</a></b>(1), etc.</p> <p>Skip list is also effective when you use the <b>-f</b> or ´gtags.files´.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre>#
# There are several ways to use Universal Ctags plug-in parser.
#
$ gtags --gtagsconf=/usr/local/share/gtags/gtags.conf --gtagslabel=universal-ctags
$ gtags --explain
or
$ export GTAGSCONF=/usr/local/share/gtags/gtags.conf
$ export GTAGSLABEL=universal-ctags
$ gtags --explain
or
# In your project
$ cp /usr/local/share/gtags/gtags.conf .
$ vi gtags.conf		# default:tc=native =&gt; default:tc=universal-ctags
$ gtags --explain</pre> <h2>DIAGNOSTICS</h2>
<p><b>Gtags</b> exits with a non-0 value if an error occurred, 0 otherwise.</p>
<p>Note that files created by <b>gtags</b> with a non-zero exit code should be considered corrupted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-global/">global</a></b>(1), <b><a href="/docs/linux/man/1-htags/">htags</a></b>(1), <b>gtags.conf</b>(5).</p>
<p>GNU Global source code tag system <br/> (http://www.gnu.org/software/global/).</p> <h2>BUG</h2>
<p>´GTAGS´ and ´GRTAGS´ are very large. In advance of using this command, check the space of your disk.</p>
<p>Assembly language support is far from complete. It extracts only ENTRY() and ALTENTRY() from source file. Probably valid only for FreeBSD and Linux kernel source.</p>
<p>C++ support is deprecated.</p>
<p>There is no concurrency control about tag files.</p> <h2>AUTHOR</h2>
<p>Shigio YAMAGUCHI, Hideki IWAMOTO and others.</p> <h2>HISTORY</h2>
<p>The <b>gtags</b> command appeared in FreeBSD 2.2.2.</p>
