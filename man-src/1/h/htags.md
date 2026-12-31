---

title: "htags(1)"
name: "htags"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htags/"
description: "htags – generate a hypertext from a set of source files"
---

<p>htags – generate a hypertext from a set of source files</p> <h2>SYNOPSIS</h2>
<pre><code>htags [-aDfFghInosTvw][-d dbpath][-m name][-t title][dir]</code></pre><h2>DESCRIPTION</h2>
<p><b>Htags</b> generates a hypertext from a set of source files of C, Yacc, Java, PHP and assembly.</p>
<p>In advance of using this command, you should execute <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1) in the root directory of a source project. Then you can execute <b>htags</b> in the same place. <b>Htags</b> makes a directory named ´HTML´, and puts a hypertext in it. You can start browsing at ´HTML/index.html´.</p>
<p>Since <b>htags</b> generates a static hypertext as long as neither <b>-D</b> nor <b>-f</b> option is not specified, you can move it anywhere and browse it by any browser without any HTTP server. If you use <b>-D</b> or <b>-f</b> option, you need to use HTTP server. Though any HTTP server is available, <b>htags-server</b>(1) is recommended.</p>
<p>This command has so many options. If you are new to <b>htags</b>, it is recommended to use <b>--suggest</b> option. With that option, <b>htags</b> chooses popular options on your behalf.</p> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>-a</b>, <b>--alphabet</b></dt> 
<dd>Make an alphabetical index suitable for a large project.</dd> 
<dt><b>--auto-completion</b>[=<i>limit</i>]</dt> 
<dd>Enable auto-completion facility for the input form. If <i>limit</i> is specified, number of candidates is limited to the value. Please note this function requires javascript language in your browser.</dd> 
<dt><b>-C</b>, <b>--directory</b> <i>dir</i></dt> 
<dd>Change the directory before doing all the work including parameter analysis.</dd> 
<dt><b>--caution</b></dt> 
<dd>Display a caution message on the top page.</dd> 
<dt><b>--cflow</b> <i>cflowfile</i></dt> 
<dd>Add a call tree by <b><a href="/docs/linux/man/1-cflow/">cflow</a></b>(1). <i>cflowfile</i> must be posix format. If you use GNU <b>cflow</b>, invoke the command at the project root directory with the <b>--format=posix</b> option. This option is deprecated; please use <b>--call-tree</b> or <b>--callee-tree</b> instead.</dd> 
<dt><b>--call-tree</b> <i>callfile</i></dt> 
<dd>Add a call tree by <b><a href="/docs/linux/man/1-cflow/">cflow</a></b>(1); <i>callfile</i> must be posix format. If you use GNU <b>cflow</b>, invoke the command at the project root directory with the <b>--format=posix</b> option.</dd> 
<dt><b>--callee-tree</b> <i>calleefile</i></dt> 
<dd>Add a callee tree by <b><a href="/docs/linux/man/1-cflow/">cflow</a></b>(1); <i>calleefile</i> must be posix format. If you use GNU <b>cflow</b>, invoke the command at the project root directory with the <b>--format=posix</b> and <b>--reverse</b> options.</dd> 
<dt><b>--colorize-warned-line</b></dt> 
<dd>Use color to highlight warned lines.</dd> 
<dt><b>--cvsweb</b> <i>url</i></dt> 
<dd>Add a link to cvsweb; <i>url</i> is used as the base of URL. When directory ´CVS´ exists in the root directory of the project, the content of ´CVS/Repository´ is used as the relative path from the base.</dd> 
<dt><b>--cvsweb-cvsroot</b> <i>cvsroot</i></dt> 
<dd>Specify cvsroot in cvsweb URL.</dd> 
<dt><b>-D</b>, <b>--dynamic</b></dt> 
<dd>Generate a tag list dynamically using CGI program. Though this option decreases both the size and generation time of hypertext, you need to start up HTTP server.</dd> 
<dt><b>-d</b>, <b>--dbpath</b> <i>dbpath</i></dt> 
<dd>Specify the directory in which ´GTAGS´ exists. The default is the current directory.</dd> 
<dt><b>--disable-grep</b></dt> 
<dd>Disable <b>grep</b> in the search form (<b>-f</b>, <b>--form</b>).</dd> 
<dt><b>--disable-idutils</b></dt> 
<dd>Disable <b>idutils</b> in the search form (<b>-f</b>, <b>--form</b>).</dd> 
<dt><b>-F</b>, <b>--frame</b></dt> 
<dd>Use frames for the top page.</dd> 
<dt><b>-f</b>, <b>--form</b></dt> 
<dd>Add a search form using CGI program. You need to start a HTTP server for it.</dd> 
<dt><b>--fixed-guide</b></dt> 
<dd>Put a fixed guide at the bottom of the screen of the browser.</dd> 
<dt><b>--full-path</b></dt> 
<dd>Use full path name in the file index. By default, use just the last component of a path.</dd> 
<dt><b>-g</b>, <b>--gtags</b></dt> 
<dd>Execute <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1) before starting job. The <b>-v</b>, <b>-w</b> and <i>dbpath</i> options are passed to <b>gtags</b>.</dd> 
<dt><b>--gtagsconf</b> <i>file</i></dt> 
<dd>Set environment variable <b>GTAGSCONF</b> to <i>file</i>.</dd> 
<dt><b>--gtagslabel</b> <i>label</i></dt> 
<dd>Set environment variable <b>GTAGSLABEL</b> to <i>label</i>.</dd> 
<dt><b>-h</b>, <b>--func-header</b>[=<i>position</i>]</dt> 
<dd>Insert a function header for each function. By default, <b>htags</b> doesn't generate them. You can choose the position using <i>position</i>, which allows one of ´before´, ´right´ or ´after´ (default).</dd> 
<dt><b>--help</b></dt> 
<dd>Print a usage message.</dd> 
<dt><b>--html-header</b> <i>file</i></dt> 
<dd>Insert a header record derived from <i>file</i> into the HTML header of each file.</dd> 
<dt><b>-I</b>, <b>--icon</b></dt> 
<dd>Use icons instead of text for some links.</dd> 
<dt><b>--insert-footer</b> <i>file</i></dt> 
<dd>Insert custom footer derived from <i>file</i> before &lt;/body&gt; tag.</dd> 
<dt><b>--insert-header</b> <i>file</i></dt> 
<dd>Insert custom header derived from <i>file</i> after &lt;body&gt; tag.</dd> 
<dt><b>--item-order</b> <i>spec</i></dt> 
<dd>Specify the order of the items in the top page. The <i>spec</i> is a string consisting of item signs in order. Each sign means as follows: ´c´: caution; ´s´: search form; ´m´: mains; ´d´: definitions; ´f´: files; ´t´: call tree. The default is ´csmdf´.</dd> 
<dt><b>-m</b>, <b>--main-func</b> <i>name</i></dt> 
<dd>Specify startup function name; the default is ´main´.</dd> 
<dt><b>--map-file</b></dt> 
<dd>Generate file ´MAP´.</dd> 
<dt><b>-n</b>, <b>--line-number</b>[=<i>columns</i>]</dt> 
<dd>Print line numbers. By default, don't print line numbers. The default value of <i>columns</i> is 4.</dd> 
<dt><b>--no-order-list</b></dt> 
<dd>Numbers are not given in list form.</dd> 
<dt><b>-o</b>, <b>--other</b></dt> 
<dd>Pick up not only source files but also other files for the file index.</dd> 
<dt><b>-s</b>, <b>--symbol</b></dt> 
<dd>Make anchors not only for definitions and references but also other symbols.</dd> 
<dt><b>--show-position</b></dt> 
<dd>Print the position string per function definition. The string can be interpreted by general editors in UNIX. The default is false.</dd> 
<dt><b>--statistics</b></dt> 
<dd>Print statistics information.</dd> 
<dt><b>--suggest</b></dt> 
<dd><b>Htags</b> chooses popular options on behalf of beginners. It is equivalent to <b>-aghInosTxv --show-position --fixed-guide</b> now.</dd> 
<dt><b>--suggest2</b></dt> 
<dd><b>Htags</b> chooses popular options on behalf of beginners. This option enables frame, AJAX and CGI facility in addition to the facilities by the <b>--suggest</b> option. It is equivalent to <b>--suggest -DfF --auto-completion --tree-view=filetree</b> now.</dd> 
<dt><b>-T</b>, <b>--table-flist</b>[=<i>rows</i>]</dt> 
<dd>Use &lt;table&gt; tag to display the file index. You can optionally specify the number of rows; the default is 5.</dd> 
<dt><b>-t</b>, <b>--title</b> <i>title</i></dt> 
<dd>Title of the hypertext. The default is the last component of the path of the current directory.</dd> 
<dt><b>--tabs</b> <i>cols</i></dt> 
<dd>Tab stops. The default is 8.</dd> 
<dt><b>--table-list</b></dt> 
<dd>Use &lt;table&gt; tag to display the tag list.</dd> 
<dt><b>--tree-view</b>[=<i>type</i>]</dt> 
<dd>Use treeview for the file index. Please note this function requires javascript language in your browser. Possible values of <i>type</i> are as follows: <i>treeview</i>, <i>filetree</i>, <i>treeview-red</i>, <i>treeview-black</i>, <i>treeview-gray</i>, <i>treeview-famfamfam</i>. The default is <i>treeview</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version number.</dd> 
<dt><b>-w</b>, <b>--warning</b></dt> 
<dd>Print warning messages.</dd> 
<dt><i>dir</i></dt> 
<dd>The directory in which the result of this command is stored. The default is the current directory.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ gtags -v
$ htags -sanohITvt 'Welcome to XXX source tour!'
$ firefox HTML/index.html</pre>
<pre>$ htags --suggest2
$ htags-server &gt;&amp; log &amp;
$ firefox http://127.0.0.1:8000</pre> <h2>FILES</h2>
<dl> 
<dt>´GTAGS´</dt> 
<dd>Tag file for definitions.</dd> 
<dt>´GRTAGS´</dt> 
<dd>Tag file for references.</dd> 
<dt>´GPATH´</dt> 
<dd>Tag file for source files.</dd> 
<dt>´gtags.conf´, ´$HOME/.globalrc´</dt> 
<dd>Configuration data for GNU Global. See <b>gtags.conf</b>(5).</dd> 
<dt>´HTML/FILEMAP´</dt> 
<dd>Mapping file for converting file name into the path of the file.</dd> 
<dt>´HTML/GTAGSROOT´</dt> 
<dd>If this file exists, CGI program ´global.cgi´ sets environment variable <b>GTAGSROOT</b> to the contents of it. If you move directory ´HTML´ from the original place, please make this file.</dd> 
<dt>´HTML/.htaccess´</dt> 
<dd>Local configuration file for Apache. This file is generated when the <b>-f</b> or <b>-D</b> options are specified.</dd> 
<dt>´HTML/index.html´</dt> 
<dd>Start-up file.</dd> 
<dt>´HTML/MAP´</dt> 
<dd>Mapping file for converting tag name into the path of tag list.</dd> 
<dt>´HTML/style.css´</dt> 
<dd>Style sheet file.</dd> 
<dt>´/usr/local/share/gtags/style.css.tmpl´</dt> 
<dd>The template of the style sheet file (´HTML/style.css´).</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>htags</b>:</p>
<dl> 
<dt><b>GTAGSCACHE</b></dt> 
<dd>The size of the B-tree cache. The default is 50000000 (bytes).</dd> 
<dt><b>GTAGSCONF</b></dt> 
<dd>Configuration file.</dd> 
<dt><b>GTAGSLABEL</b></dt> 
<dd>Configuration label. The default is ´default´.</dd> 
<dt><b>HTAGS_OPTIONS</b></dt> 
<dd>The value of this variable is inserted in the head of arguments.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>The location used to stored temporary files. The default is ´/tmp´.</dd> 
<dt><b>GTAGSFORCECPP</b></dt> 
<dd>If this variable is set, each file whose suffix is ´.h´ is treated as a C++ source file.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The following configuration variables affect the execution of <b>htags</b>:</p>
<dl> 
<dt>datadir(string)</dt> 
<dd>Shared data directory. The default is ´/usr/local/share´ but you can change the value using configure script. <b>Htags</b> looks up template files in the ´gtags´ directory in this data directory.</dd> 
<dt>include_file_suffixes(comma separated list)</dt> 
<dd>Suffixes of include files. The default is: <br/> ´h,hh,hxx,hpp,H,inc.php´.</dd> 
<dt>langmap(comma separated list)</dt> 
<dd>Language mapping. Each comma-separated map consists of the language name, a colon, and a list of file extensions. Default mapping is: <br/> ´c:.c.h,yacc:.y,asm:.s.S,java:.java,cpp:.c++.cc.hh.cpp.cxx.hxx.hpp.C.H,php:.php.php3.phtml´.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>Htags</b> exits with a non-0 value if an error occurred, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>htags-server</b>(1), <b><a href="/docs/linux/man/1-global/">global</a></b>(1), <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1), <b>gtags.conf</b>(5).</p>
<p>GNU Global source code tag system <br/> (http://www.gnu.org/software/global/).</p> <h2>BUG</h2>
<p>Generated hypertext is VERY LARGE. In advance, check the space of your disk.</p>
<p>PHP support is far from complete.</p>
<p>The <b>-f</b> and <b>-D</b> options generate CGI programs. If you open the hypertext to the public, please recognize security dangers.</p>
<p>Htags does not support plug-in parser.</p> <h2>AUTHOR</h2>
<p>Shigio YAMAGUCHI, Hideki IWAMOTO and others.</p> <h2>HISTORY</h2>
<p>The <b>htags</b> command appeared in FreeBSD 2.2.2.</p>
