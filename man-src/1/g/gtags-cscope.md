---

title: "gtags-cscope(1)"
name: "gtags-cscope"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtags-cscope/"
description: "gtags-cscope – interactively examine a C program"
---

<p>gtags-cscope – interactively examine a C program</p> <h2>SYNOPSIS</h2>
<pre><code>gtags-cscope [-abCdehilLvV][-F file ][-012345678 pattern][-p n]</code></pre><h2>DESCRIPTION</h2>
<p><b>gtags-cscope</b> is an interactive, screen-oriented tool that allows the user to browse through source files for specified elements of code.</p>
<p><b>gtags-cscope</b> builds the symbol cross-reference the first time it is used on the source files for the program being browsed. On a subsequent invocation, <b>gtags-cscope</b> rebuilds the cross-reference only if a source file has changed or the list of source files is different. When the cross-reference is rebuilt, it is updated incrementally, which makes rebuilding faster than the initial build.</p>
<p><b>gtags-cscope</b> is a tool which just borrows user interface of cscope; it is Global itself for the substance.</p> <h2>OPTIONS</h2>
<p>Some command line arguments can only occur as the only argument in the execution of <b>gtags-cscope</b>. They cause the program to just print out some output and exit immediately:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>View the long usage help display.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number of <b>gtags-cscope</b>.</dd> 
<dt><b>--help</b></dt> 
<dd>Same as <b>-h</b></dd> 
<dt><b>--version</b></dt> 
<dd>Same as <b>-V</b></dd>
</dl>
<p>The following options can appear in any combination:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Print absolute path names.</dd> 
<dt><b>-b</b></dt> 
<dd>Build the cross-reference only.</dd> 
<dt><b>-C</b></dt> 
<dd>Ignore letter case when searching.</dd> 
<dt><b>-d</b></dt> 
<dd>Do not update the cross-reference.</dd> 
<dt><b>-e</b></dt> 
<dd>Suppress the ´^e´ command prompt between files.</dd> 
<dt><b>-F</b> <i>file</i></dt> 
<dd>Read symbol reference lines from <i>file</i>. (A symbol reference file is created by &gt; and &gt;&gt;, and can also be read using the &lt; command, described under ``Issuing Subsequent Requests'', below.)</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore SIGINT signal in line-oriented mode.</dd> 
<dt><b>-L</b></dt> 
<dd>Do a single search with line-oriented output when used with the -num pattern option.</dd> 
<dt><b>-l</b></dt> 
<dd>Line-oriented interface. This option implies the <b>-d</b> option.</dd> 
<dt><b>-[0-9]</b> <i>pattern</i></dt> 
<dd>Go to input field <i>num</i> (counting from 0) and find <i>pattern</i>.</dd> 
<dt><b>-p</b> <i>n</i></dt> 
<dd>Display the last <i>n</i> file path components instead of the default (1). Use ´0´ to not display the file name at all.</dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose in line-oriented mode.</dd>
</dl> <h2>Requesting the initial search</h2>
<p>After the cross-reference is ready, <b>gtags-cscope</b> will display this menu:</p>

<pre>Find this symbol:
Find this global definition:
Find functions called by this function (N/A):
Find references of this function:
Find this text string:
Change this text string:
Find this egrep pattern:
Find this file:
Find files #including this file:
Find assignments to this symbol:</pre>
<p>Press the &lt;Up&gt; or &lt;Down&gt; keys repeatedly to move to the desired input field, type the text to search for, and then press the &lt;Return&gt; key.</p> <h2>Issuing subsequent requests</h2>
<p>If the search is successful, any of these single-character commands can be used:</p>
<dl> 
<dt>0-9a-zA-Z</dt> 
<dd>Edit the file referenced by the given line number.</dd> 
<dt>&lt;Space&gt;</dt> 
<dd>Display next set of matching lines.</dd> 
<dt>&lt;Tab&gt;</dt> 
<dd>Alternate between the menu and the list of matching lines</dd> 
<dt>&lt;Up&gt;</dt> 
<dd>Move to the previous menu item (if the cursor is in the menu) or move to the previous matching line (if the cursor is in the matching line list).</dd> 
<dt>&lt;Down&gt;</dt> 
<dd>Move to the next menu item (if the cursor is in the menu) or move to the next matching line (if the cursor is in the matching line list).</dd> 
<dt>+</dt> 
<dd>Display next set of matching lines.</dd> 
<dt>-</dt> 
<dd>Display previous set of matching lines.</dd> 
<dt>^e</dt> 
<dd>Edit displayed files in order.</dd> 
<dt>&gt;</dt> 
<dd>Write the displayed list of lines to a file.</dd> 
<dt>&gt;&gt;</dt> 
<dd>Append the displayed list of lines to a file.</dd> 
<dt>&lt;</dt> 
<dd>Read lines from a file that is in symbol reference format (created by ´&gt;´ or ´&gt;&gt;´), just like the <b>-F</b> option.</dd> 
<dt>^</dt> 
<dd>Filter all lines through a shell command and display the resulting lines, replacing the lines that were already there.</dd> 
<dt>|</dt> 
<dd>Pipe all lines to a shell command and display them without changing them.</dd> 
<dt>^g</dt> 
<dd>Read lines from the result of the execution of <b><a href="/docs/linux/man/1-global/">global</a></b>(1).</dd>
</dl>
<p>At any time these single-character commands can also be used:</p>
<dl> 
<dt>&lt;Return&gt;</dt> 
<dd>Move to next input field.</dd> 
<dt>^n</dt> 
<dd>Move to next input field.</dd> 
<dt>^p</dt> 
<dd>Move to previous input field.</dd> 
<dt>^y</dt> 
<dd>Search with the last text typed.</dd> 
<dt>^b</dt> 
<dd>Move to previous input field and search pattern.</dd> 
<dt>^f</dt> 
<dd>Move to next input field and search pattern.</dd> 
<dt>^c</dt> 
<dd>Toggle ignore/use letter case when searching. (When ignoring letter case, a search for ´FILE´ will match ´File´ and ´file´.)</dd> 
<dt>^r</dt> 
<dd>Rebuild the cross-reference.</dd> 
<dt>!</dt> 
<dd>Start an interactive shell (type ´^d´ to return to <b>gtags-cscope</b>).</dd> 
<dt>^l</dt> 
<dd>Redraw the screen.</dd> 
<dt>?</dt> 
<dd>Give help information about <b>gtags-cscope</b> commands.</dd> 
<dt>^d</dt> 
<dd>Exit <b>gtags-cscope</b>.</dd>
</dl>
<p>NOTE: If the first character of the text to be searched for matches one of the above commands, escape it by typing a ´\' (backslash) first.</p>
<p>Substituting new text for old text</p>
<p>After the text to be changed has been typed, <b>gtags-cscope</b> will prompt for the new text, and then it will display the lines containing the old text. Select the lines to be changed with these single-character commands:</p>
<dl> 
<dt>0-9a-zA-Z</dt> 
<dd>Mark or unmark the line to be changed.</dd> 
<dt>*</dt> 
<dd>Mark or unmark all displayed lines to be changed.</dd> 
<dt>&lt;Space&gt;</dt> 
<dd>Display next set of lines.</dd> 
<dt>+</dt> 
<dd>Display next set of lines.</dd> 
<dt>-</dt> 
<dd>Display previous set of lines.</dd> 
<dt>^a</dt> 
<dd>Mark or unmark all lines to be changed.</dd> 
<dt>^d</dt> 
<dd>Change the marked lines and exit.</dd> 
<dt>&lt;Esc&gt;</dt> 
<dd>Exit without changing the marked lines.</dd> 
<dt>!</dt> 
<dd>Start an interactive shell (type ´^d´ to return to <b>gtags-cscope</b>).</dd> 
<dt>^l</dt> 
<dd>Redraw the screen.</dd> 
<dt>?</dt> 
<dd>Give help information about <b>gtags-cscope</b> commands.</dd> 
<dt>Special keys</dt> 
<dd>If your terminal has arrow keys that work in <b>vi</b>, you can use them to move around the input fields. The up-arrow key is useful to move to the previous input field instead of using the &lt;Tab&gt; key repeatedly. If you have &lt;CLEAR&gt;, &lt;NEXT&gt;, or &lt;PREV&gt; keys they will act as the ´^l´, ´+´, and ´-´ commands, respectively.</dd>
</dl> <h2>Line-Oriented interface</h2>
<p>The <b>-l</b> option lets you use <b>gtags-cscope</b> where a screen-oriented interface would not be useful, for example, from another screen-oriented program.</p>
<p><b>gtags-cscope</b> will prompt with ´&gt;&gt;´ when it is ready for an input line, which starts with the field number (counting from 0), immediately followed by the search pattern. For example, ´1main´ finds the definition of the ´main´ function.</p>
<p>If you just want a single search, instead of the <b>-l</b> option use the <b>-L</b> and <b>-num </b><i>pattern</i><b></b><i> options,</i> <i>and you won't get the ´&gt;&gt;´ prompt.</i></p>
<p>For <b>-l</b>, <b>gtags-cscope</b> outputs the number of reference lines: <br/> cscope: 2 lines</p>
<p>For each reference found, <b>gtags-cscope</b> outputs a line consisting of the file name, function name, line number, and line text, separated by spaces. For example: <br/> main.c main 161 main(argc, argv)</p>
<p>Note that the editor is not called to display a single reference, unlike the screen-oriented interface.</p>
<p>You can use the ´c´ command to toggle ignore/use letter case when searching. (When ignoring letter case, a search for ´FILE´ will match ´File´ and ´file´.)</p>
<p>You can use the ´r´ command to rebuild the database.</p>
<p><b>gtags-cscope</b> will quit when it detects end-of-file, or when the first character of an input line is ´^d´ or ´q´.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables are of <b>cscope</b> origin.</p>
<dl> 
<dt><b>CSCOPE_EDITOR</b></dt> 
<dd>Overrides the <b>EDITOR</b> and <b>VIEWER</b> variables. Use this if you wish to use a different editor with <b>cscope</b> than that specified by your <b>EDITOR</b>/<b>VIEWER</b> variables.</dd> 
<dt><b>CSCOPE_LINEFLAG</b></dt> 
<dd>Format of the line number flag for your editor. By default, <b>cscope</b> invokes your editor via the equivalent of ´editor +<i>N</i> <i>file</i>´, where <i>N</i> is the line number that the editor should jump to. This format is used by both <b>emacs</b> and <b>vi</b>. If your editor needs something different, specify it in this variable, with ´%s´ as a placeholder for the line number. Eg: if your editor needs to be invoked as ´editor -#103 <i>file</i>´ to go to line 103, set this variable to ´-#%s´.</dd> 
<dt><b>CSCOPE_LINEFLAG_AFTER_FILE</b></dt> 
<dd>Set this variable to ´yes´ if your editor needs to be invoked with the line number option after the filename to be edited. To continue the example from <b>CSCOPE_LINEFLAG</b>, above: if your editor needs to see ´editor <i>file</i> -#<i>number</i>´, set this environment variable. Users of most standard editors (<b>vi</b>, <b>emacs</b>) do not need to set this variable.</dd> 
<dt><b>EDITOR</b></dt> 
<dd>Preferred editor, which defaults to <b>vi</b>.</dd> 
<dt><b>HOME</b></dt> 
<dd>Home directory, which is automatically set at login.</dd> 
<dt><b>SHELL</b></dt> 
<dd>Preferred shell, which defaults to <b>sh</b>.</dd> 
<dt><b>TERM</b></dt> 
<dd>Terminal type, which must be a screen terminal.</dd> 
<dt><b>TERMINFO</b></dt> 
<dd>Terminal information directory full path name. If your terminal is not in the standard terminfo directory, see <b>curses</b> and <b>terminfo</b> for how to make your own terminal description.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Temporary file directory, which defaults to ´/tmp´.</dd> 
<dt><b>VIEWER</b></dt> 
<dd>Preferred file display program (such as <b>less</b>), which overrides <b>EDITOR</b> (see above).</dd>
</dl>
<p>The following environment variables are of <b>Global</b> origin.</p>
<dl> 
<dt><b>GTAGSCONF</b></dt> 
<dd>Configuration file.</dd> 
<dt><b>GTAGSGLOBAL</b></dt> 
<dd>If this variable is set, ´$GTAGSGLOBAL´ is used as the name of <b><a href="/docs/linux/man/1-global/">global</a></b>(1). The default is <b>global</b>.</dd> 
<dt><b>GTAGSGTAGS</b></dt> 
<dd>If this variable is set, ´$GTAGSGTAGS´ is used as the name of <b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1). The default is <b>gtags</b>.</dd> 
<dt><b>GTAGSDBPATH</b></dt> 
<dd>The directory in which the tag files exist. This value is ignored when <b>GTAGSROOT</b> is not defined.</dd> 
<dt><b>GTAGSLABEL</b></dt> 
<dd>Configuration label. The default is ´default´.</dd> 
<dt><b>GTAGSLIBPATH</b></dt> 
<dd>If this variable is set, it is used as the path to search for library functions. If the specified tags is not found in the project, <b>global</b> also searches in these paths. Since only ´GTAGS´ is targeted in the retrieval, this variable is ignored when <b>-r</b> or <b>-s</b> is specified.</dd> 
<dt><b>GTAGSROOT</b></dt> 
<dd>The root directory of the project.</dd> 
<dt><b>MAKEOBJDIR</b></dt> 
<dd>If this variable is set, ´$MAKEOBJDIR´ is used as the name of BSD-style objdir. The default is ´obj´.</dd> 
<dt><b>MAKEOBJDIRPREFIX</b></dt> 
<dd>If this variable is set, ´$MAKEOBJDIRPREFIX´ is used as the prefix of BSD-style objdir. The default is ´/usr/obj´.</dd>
</dl> <h2>FILES</h2>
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
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1), <b><a href="/docs/linux/man/1-global/">global</a></b>(1), <b><a href="/docs/linux/man/1-htags/">htags</a></b>(1).</p>
<p>GNU Global source code tag system <br/> (http://www.gnu.org/software/global/).</p> <h2>BUG</h2>
<p>The function field of the display is almost &lt;unknown&gt; since <b>Global</b> doesn't recognize it.</p>
<p>´Find functions called by this function´ is not implemented.</p> <h2>AUTHOR</h2>
<p>Joe Steffen (original author) and others.</p> <h2>HISTORY</h2>
<p><b>Cscope</b> was originally developed at Bell Labs in the early 1980s, and was released as free software under the BSD license in April 2000. <b>Gtags-cscope</b> is a derivative of <b>cscope</b> to use <b>Global</b> as the back-end. Its line-oriented interface was originally written in 2006, and was re-implemented in 2011 using <b>cscope</b> itself.</p>
