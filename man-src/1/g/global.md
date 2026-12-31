---

title: "global(1)"
name: "global"
section: "1"
letter: "g"
url: "/docs/linux/man/1-global/"
description: "global – print locations of given symbols"
---

<p>global – print locations of given symbols</p> <h2>SYNOPSIS</h2>
<pre><code>global [-adEFGilMnNqrstTvx][-S dir][-e] pattern
global -c[dFiIMoOPqrsTv] prefix
global -f[adlnqrstvx][-L file-list][-S dir] files
global -g[aEGilMnoOqtvVx][-L file-list][-S dir][-e] pattern [files]
global -I[ailMnqtvx][-S dir][-e] pattern
global -P[aEGilMnoOqtvVx][-S dir][-e] pattern
global -p[qrv]
global -u[qv]</code></pre><h2>DESCRIPTION</h2>
<p><b>Global</b> finds locations of given symbols in C, Yacc, Java, PHP and assembly source files, and prints the path name, line number and line image of the locations. <b>Global</b> can locate not only definitions but also references and other symbols.</p>
<p><b>Global</b> can treat a source tree, that is, a directory that has sub-directories and source files, as a project. In advance of using this command, you must execute <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1) at the root directory of the project which you want to investigate to make tag files. Then you can use <b>global</b> command anywhere in the project. You need not specify where the tag file is. Instead, <b>global</b> locates it by itself.</p>
<p>You can specify a regular expression for <i>pattern</i>. <b>Global</b> understands two different versions of regular expression syntax: basic and extended (default).</p> <h2>COMMANDS</h2>
<p>The following commands are available:</p>
<dl> 
<dt>&lt;no command&gt; <i>pattern</i></dt> 
<dd>No command means tag search command. Print tags which match to <i>pattern</i>. By default, print definition tags.</dd> 
<dt><b>-c</b>, <b>--completion[=</b><i>limit</i><b>]</b><i> [</i><i>prefix</i><i>]</i></dt> 
<dd>Print symbols which start with <i>prefix</i>. If <i>prefix</i> is not given, print all symbols. If <i>limit</i> is given, print up to limit lines.</dd> 
<dt><b>-f</b>, <b>--file</b> <i>files</i></dt> 
<dd>Print all tags in the <i>files</i>. This command implies the <b>-x</b> option.</dd> 
<dt><b>-g</b>, <b>--grep</b> <i>pattern</i> [<i>files</i>]</dt> 
<dd>Print all lines which match to the <i>pattern</i>. If <i>files</i> are given, this command searches in those files.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a usage message.</dd> 
<dt><b>-I</b>, <b>--idutils</b> <i>pattern</i></dt> 
<dd>Print all lines which match to <i>pattern</i>. This function uses <b>idutils</b>(1) as a search engine. To use this command, you need to install <b>idutils</b>(1) in your system and execute <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1) with the <b>-I</b> option.</dd> 
<dt><b>-P</b>, <b>--path</b> [<i>pattern</i>]</dt> 
<dd>Print path names which match to <i>pattern</i>. If no pattern is given, print all paths in the project.</dd> 
<dt><b>-p</b>, <b>--print-dbpath</b></dt> 
<dd>Print location of ´GTAGS´.</dd> 
<dt><b>--print</b> <i>name</i></dt> 
<dd>Print location of <i>name</i>, which may be one of: ´root´, ´dbpath´ or ´conf´. ´root´ means project's root directory. ´dbpath´ means a directory where tag databases exist. ´conf´ means configuration file.</dd> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>Update tag files incrementally. This command internally invokes <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1). You can execute this command anywhere in the project, differing from <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1).</dd> 
<dt><b>--version</b></dt> 
<dd>Show version number.</dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>-a</b>, <b>--absolute</b></dt> 
<dd>Print absolute path names. By default, print relative path names.</dd> 
<dt><b>--color</b> <i>when</i></dt> 
<dd>Use color to highlight the pattern within the line; <i>when</i> may be one of: <i>never</i>, <i>always</i> or <i>auto</i> (default). The default color is bold red text on current background; the environment variable <b>GREP_COLORS</b> (only <b>mt</b> and <b>ms</b> are effective at present) or <b>GREP_COLOR</b> defines it. This option is effective to the following commands: &lt;no command&gt;, -f, -g, -I, -P.</dd> 
<dt><b>-C</b>, <b>--directory</b> <i>dir</i></dt> 
<dd>Change the directory before doing all the work including parameter analysis.</dd> 
<dt><b>-d</b>, <b>--definition</b></dt> 
<dd>Print locations of definitions.</dd> 
<dt><b>-e</b>, <b>--regexp</b> <i>pattern</i></dt> 
<dd>Use <i>pattern</i> as the pattern; useful to protect patterns starting with ´-´.</dd> 
<dt><b>-E</b>, <b>--extended-regexp</b></dt> 
<dd>Interpret <i>pattern</i> as a extended regular expression. This is the default.</dd> 
<dt><b>--encode-path</b> <i>chars</i></dt> 
<dd>Convert path characters in <i>chars</i> into a ´%´ symbol, followed by the two-digit hexadecimal representation of the character. A blank will be converted to ´%20´.</dd> 
<dt><b>-F</b>, <b>--first-match</b></dt> 
<dd>End the search without going through all the tag files listed in <b>GTAGSLIBPATH</b> when tags are found in a tag file. This is the default.</dd> 
<dt><b>--from-here</b> <i>context</i></dt> 
<dd>Decide tag type by <i>context</i>. Its syntax should be ´lineno:path´. If the context is a definition of the pattern then use <b>-r</b>, else if there is at least one definition of the pattern then use <b>-d</b>, else use <b>-s</b>. If this option is specified then <b>-d</b>, <b>-r</b> and <b>-s</b> on the command line are ignored. Regular expression is not allowed for <i>pattern</i>. This option assumes use in conversational environments such as editors and IDEs.</dd> 
<dt><b>-G</b>, <b>--basic-regexp</b></dt> 
<dd>Interpret <i>pattern</i> as a basic regular expression. The default is an extended regular expression.</dd> 
<dt><b>--gtagsconf</b> <i>file</i></dt> 
<dd>Set environment variable <b>GTAGSCONF</b> to <i>file</i>.</dd> 
<dt><b>--gtagslabel</b> <i>label</i></dt> 
<dd>Set environment variable <b>GTAGSLABEL</b> to <i>label</i>.</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Ignore case distinctions in the pattern.</dd> 
<dt><b>-L</b>, <b>--file-list</b> <i>file</i></dt> 
<dd>Obtain files from <i>file</i> in addition to the arguments. The argument <i>file</i> can be set to '-' to accept a list of files from the standard input. File names must be separated by newline.</dd> 
<dt><b>-l</b>, <b>--local</b></dt> 
<dd>Print only tags which exist under the current directory.</dd> 
<dt><b>--literal</b></dt> 
<dd>Execute literal search instead of regular expression search. This option works with the tag search command, <b>-g</b> command, <b>-P</b> command and <b>-I</b> command.</dd> 
<dt><b>-M</b>, <b>--match-case</b></dt> 
<dd>Search is case-sensitive. This is the default.</dd> 
<dt><b>--match-part </b><i>part</i><b></b><i></i></dt> 
<dd>Specify how path name completion should match, where <i>part</i> is one of: ´first´, ´last´ or ´all´ (default). This option is valid only with the <b>-c</b> command in conjunction with <b>-P</b>.</dd> 
<dt><b>-n</b>, <b>--nofilter</b></dt> 
<dd>Suppress sort filter and path conversion filter.</dd> 
<dt><b>-N</b>, <b>--nearness</b>[=<i>start</i>]</dt> 
<dd>Use Nearness sort method (sorting by closest from <i>start</i>) for the output. By default, alphabetical sort method is used. This option is effective for the tag search command, <b>-P</b> command and <b>-g</b> command. As an exception, <b>-g</b> command ignores this option when files are specified by arguments. The nearness is defined by how many parent directories to go up to reach the target. The result of nearness sort is concatenation of the following ([0]-[n]) in this order. The default of <i>start</i> is the current directory. <pre>[0] If the start is a file, output of local search in the file.
[1] Output of local search in the start directory except for [0].
[2] Output of local search in the parent directory except for [0]-[1].
[3] Output of local search in the grandparent directory except for [0]-[2].
... (repeat until the project root directory)
[n] Output of local search in the project root directory except for [0]-[n-1].</pre> In each directory, they are sorted by alphabetical order.</dd> 
<dt><b>-O</b>, <b>--only-other</b></dt> 
<dd>Treat only text files other than source code, like ´README´. This option is valid only with the <b>-g</b> or <b>-P</b> command. This option overrides the <b>-o</b> option.</dd> 
<dt><b>-o</b>, <b>--other</b></dt> 
<dd>Treat not only source files but also text files other than source code, like ´README´. This option is valid only with the <b>-g</b> or <b>-P</b> command.</dd> 
<dt><b>--path-style</b> <i>format</i></dt> 
<dd>Print path names using <i>format</i>, which may be one of: ´relative´, ´absolute´, ´shorter´, ´abslib´ or ´through´. ´relative´ means relative path. ´absolute´ means absolute path. ´shorter´ means the shorter one of relative and absolute path. ´abslib´ means absolute path for libraries (GTAGSLIBPATH) and relative path for the rest. ´through´ means the relative path from the project root directory (internal format of GPATH). The default is ´relative´. The <b>--path-style</b> option is given more priority than the <b>-a</b> option.</dd> 
<dt><b>--print0</b></dt> 
<dd>Print each record followed by a null character instead of a newline.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet mode.</dd> 
<dt><b>-r</b>, <b>--reference</b>, <b>--rootdir</b></dt> 
<dd>Print reference tags. Reference means the reference to a symbol which has definitions. With the <b>-p</b> option, print the root directory of the project.</dd> 
<dt><b>--result</b> <i>format</i></dt> 
<dd>Print out using <i>format</i>, which may be one of: ´path´ (default), ´ctags´, ´ctags-x´, ´grep´ or ´cscope´. The <b>--result=ctags</b> and <b>--result=ctags-x</b> options are equivalent to the <b>-t</b> and <b>-x</b> options respectively. The <b>--result</b> option is given more priority than the <b>-t</b> and <b>-x</b> options.</dd> 
<dt><b>--single-update</b> <i>file</i></dt> 
<dd>Update tag files using <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1) with the <b>--single-update</b> option. It is considered that <i>file</i> was added, updated or deleted, and there is no change in other files. This option implies the <b>-u</b> option.</dd> 
<dt><b>-s</b>, <b>--symbol</b></dt> 
<dd>Print other symbol tags. Other symbol means the reference to a symbol which has no definition.</dd> 
<dt><b>-S</b>, <b>--scope</b> <i>dir</i></dt> 
<dd>Print only tags which exist under <i>dir</i> directory. It is similar to the <b>-l</b> option, but you need not change directory.</dd> 
<dt><b>-T</b>, <b>--through</b></dt> 
<dd>Go through all the tag files listed in <b>GTAGSLIBPATH</b>. By default, stop searching when tag is found. This option is ignored when either <b>-s</b>, <b>-r</b> or <b>-l</b> option is specified.</dd> 
<dt><b>-t</b>, <b>--tags</b></dt> 
<dd>Use standard ctags format.</dd> 
<dt><b>-V</b>, <b>--invert-match</b></dt> 
<dd>Invert the sense of matching, to select non-matching lines. This option is valid only with the <b>-g</b> or <b>-P</b> commands.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-x</b>, <b>--cxref</b></dt> 
<dd>Use standard ctags cxref (with <b>-x</b>) format.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ ls -F
Makefile      src/    lib/
$ gtags
$ ls G*
GPATH   GRTAGS  GTAGS
$ global main
src/main.c
$ (cd src; global main)
main.c
$ global -x main
main              10 src/main.c  main (argc, argv) {
$ global -f src/main.c
main              10 src/main.c  main (argc, argv) {
func1             55 src/main.c  func1() {
func2             72 src/main.c  func2() {
func3            120 src/main.c  func3() {
$ global -x '^[sg]et'
set_num           20 lib/util.c  set_num(values) {
get_num           30 lib/util.c  get_num() {
$ global -rx set_num
set_num          113 src/op.c            set_num(32);
set_num          225 src/opop.c               if (set_num(0) &gt; 0) {
$ global strlen
$ (cd /usr/src/sys; gtags)
$ export GTAGSLIBPATH=/usr/src/sys
$ global -a strlen
/usr/src/sys/libkern/strlen.c
$ (cd /usr/src/lib; gtags)
$ GTAGSLIBPATH=/usr/src/lib:/usr/src/sys
$ global -a strlen
/usr/src/lib/libc/string/strlen.c</pre> <h2>FILES</h2>
<dl> 
<dt>´GTAGS´</dt> 
<dd>Tag file for definitions.</dd> 
<dt>´GRTAGS´</dt> 
<dd>Tag file for references.</dd> 
<dt>´GPATH´</dt> 
<dd>Tag file for source files.</dd> 
<dt>´GTAGSROOT´</dt> 
<dd>If environment variable <b>GTAGSROOT</b> is not set and file ´GTAGSROOT´ exists in the same directory as ´GTAGS´ then <b>global</b> sets <b>GTAGSROOT</b> to the contents of the file.</dd> 
<dt>´gtags.conf´, ´$HOME/.globalrc´</dt> 
<dd>Configuration data for GNU Global. See <b>gtags.conf</b>(5).</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>global</b>:</p>
<dl> 
<dt><b>GREP_COLOR</b></dt> 
<dd>The color to use for <b>--color</b>; <b>GREP_COLORS</b> has precedence.</dd> 
<dt><b>GREP_COLORS</b></dt> 
<dd>The color (<i>mt</i> or <i>ms</i>) to use for <b>--color</b>; see <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1).</dd> 
<dt><b>GTAGSBLANKENCODE</b></dt> 
<dd>If this variable is set, the <b>--encode-path=&quot; &lt;TAB&gt;&quot;</b> option is specified.</dd> 
<dt><b>GTAGSCACHE</b></dt> 
<dd>The size of the B-tree cache. The default is 50000000 (bytes).</dd> 
<dt><b>GTAGSCONF</b></dt> 
<dd>Configuration file.</dd> 
<dt><b>GTAGSDBPATH</b></dt> 
<dd>The directory in which the tag files exist. This value is ignored when <b>GTAGSROOT</b> is not defined. Use of this variable is not recommended.</dd> 
<dt><b>GTAGSFORCECPP</b></dt> 
<dd>If this variable is set, each file whose suffix is ´.h´ is treated as a C++ source file.</dd> 
<dt><b>GTAGSLABEL</b></dt> 
<dd>Configuration label. The default is <i>default</i>.</dd> 
<dt><b>GTAGSLIBPATH</b></dt> 
<dd>If this variable is set, it is used as the path to search for library functions. If the given symbol is not found in the current project, <b>global</b> also searches in these paths. Since only ´GTAGS´ is targeted in the retrieval, this variable is ignored when <b>-r</b> or <b>-s</b> is specified.</dd> 
<dt><b>GTAGSLOGGING</b></dt> 
<dd>If this variable is set, ´$GTAGSLOGGING´ is used as the path name of a log file. There is no default value.</dd> 
<dt><b>GTAGSROOT</b></dt> 
<dd>The root directory of the project. Usually, it is recognized by existence of ´GTAGS´. Use of this variable is not recommended.</dd> 
<dt><b>GTAGSTHROUGH</b></dt> 
<dd>If this variable is set, the <b>-T</b> option is specified.</dd> 
<dt><b>GTAGSOBJDIR</b>, <b>MAKEOBJDIR</b></dt> 
<dd>If eigher of the two variable is set, it is used as the name of BSD-style objdir. The former is given priority. The default is ´obj´.</dd> 
<dt><b>GTAGSOBJDIRPREFIX</b>, <b>MAKEOBJDIRPREFIX</b></dt> 
<dd>If eigher of the two variable is set, it is used as the prefix of BSD-style objdir. The former is given priority. The default is ´/usr/obj´.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The following configuration variables affect the execution of <b>global</b>:</p>
<dl> 
<dt>icase_path (boolean)</dt> 
<dd>Ignore case distinctions in <i>pattern</i>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>Global</b> exits with a non-0 value if an error occurred, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1), <b><a href="/docs/linux/man/1-htags/">htags</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b>gtags.conf</b>(5).</p>
<p>GNU Global source code tag system <br/> (http://www.gnu.org/software/global/).</p> <h2>AUTHOR</h2>
<p>Shigio YAMAGUCHI, Hideki IWAMOTO and others.</p> <h2>HISTORY</h2>
<p>The <b>global</b> command appeared in FreeBSD 2.2.2.</p>
