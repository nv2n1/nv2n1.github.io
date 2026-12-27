---
title: "tcl_startOfPreviousWord(3)"
name: "tcl_startofpreviousword"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_startofpreviousword/"
description: "auto_execok, auto_import, auto_load, auto_mkindex, auto_qualify, auto_reset, parray, tcl_findLibrary, tcl_endOfWord, tcl_nonwordchars, tcl_startOfNextWord, tcl_startOfPreviousWord, tcl_wordBreakAfter, tcl_wordBreakBefore, tcl_wordchars – standard library of Tcl procedures"
---

<p>auto_execok, auto_import, auto_load, auto_mkindex, auto_qualify, auto_reset, parray, tcl_findLibrary, tcl_endOfWord, tcl_nonwordchars, tcl_startOfNextWord, tcl_startOfPreviousWord, tcl_wordBreakAfter, tcl_wordBreakBefore, tcl_wordchars - standard library of Tcl procedures</p> <h2>SYNOPSIS</h2>
<pre><code>auto_execok cmd
auto_import pattern
auto_load cmd
auto_mkindex dir pattern pattern ...
auto_qualify command namespace
auto_reset
tcl_findLibrary basename version patch initScript enVarName varName
parray arrayName ?pattern?
tcl_endOfWord str start
tcl_startOfNextWord str start
tcl_startOfPreviousWord str start
tcl_wordBreakAfter str start
tcl_wordBreakBefore str start</code></pre><h2>INTRODUCTION</h2>
<p>Tcl includes a library of Tcl procedures for commonly-needed functions. The procedures defined in the Tcl library are generic ones suitable for use by many different applications. The location of the Tcl library is returned by the <b>info library</b> command. In addition to the Tcl library, each application will normally have its own library of support procedures as well; the location of this library is normally given by the value of the <b>$</b><i>app</i><b>_library</b> global variable, where <i>app</i> is the name of the application. For example, the location of the Tk library is kept in the variable <b>tk_library</b>.</p>
<p>To access the procedures in the Tcl library, an application should source the file <b>init.tcl</b> in the library, for example with the Tcl command</p>
 <pre><b>source [file join [info library] init.tcl]</b></pre> <p>If the library procedure <b>Tcl_Init</b> is invoked from an application's <b>Tcl_AppInit</b> procedure, this happens automatically. The code in <b>init.tcl</b> will define the <b>unknown</b> procedure and arrange for the other procedures to be loaded on-demand using the auto-load mechanism defined below.</p> <h2>COMMAND PROCEDURES</h2>
<p>The following procedures are provided in the Tcl library:</p>
<dl> 
<dt><b>auto_execok </b><i>cmd</i></dt> 
<dd>Determines whether there is an executable file or shell builtin by the name <i>cmd</i>. If so, it returns a list of arguments to be passed to <b>exec</b> to execute the executable file or shell builtin named by <i>cmd</i>. If not, it returns an empty string. This command examines the directories in the current search path (given by the PATH environment variable) in its search for an executable file named <i>cmd</i>. On Windows platforms, the search is expanded with the same directories and file extensions as used by <b>exec</b>. <b>Auto_execok</b> remembers information about previous searches in an array named <b>auto_execs</b>; this avoids the path search in future calls for the same <i>cmd</i>. The command <b>auto_reset</b> may be used to force <b>auto_execok</b> to forget its cached information.</dd>
</dl> <p>For example, to run the <i>umask</i> shell builtin on Linux, you would do:</p>
 <pre>exec {*}[<b>auto_execok</b> umask]</pre> <p>To run the <i>DIR</i> shell builtin on Windows, you would do:</p>
 <pre>exec {*}[<b>auto_execok</b> dir]</pre> <p>To discover if there is a <i>frobnicate</i> binary on the user's PATH, you would do:</p>
 <pre>set mayFrob [expr {[llength [<b>auto_execok</b> frobnicate]] &gt; 0}]</pre> <dl> 
<dt><b>auto_import </b><i>pattern</i></dt> 
<dd><b>Auto_import</b> is invoked during <b>namespace import</b> to see if the imported commands specified by <i>pattern</i> reside in an autoloaded library. If so, the commands are loaded so that they will be available to the interpreter for creating the import links. If the commands do not reside in an autoloaded library, <b>auto_import</b> does nothing. The pattern matching is performed according to the matching rules of <b>namespace import</b>.</dd>
</dl> <p>It is not normally necessary to call this command directly.</p> <dl> 
<dt><b>auto_load </b><i>cmd</i></dt> 
<dd>This command attempts to load the definition for a Tcl command named <i>cmd</i>. To do this, it searches an <i>auto-load path</i>, which is a list of one or more directories. The auto-load path is given by the global variable <b>auto_path</b> if it exists. If there is no <b>auto_path</b> variable, then the <b>TCLLIBPATH</b> environment variable is used, if it exists. Otherwise the auto-load path consists of just the Tcl library directory. Within each directory in the auto-load path there must be a file <b>tclIndex</b> that describes one or more commands defined in that directory and a script to evaluate to load each of the commands. The <b>tclIndex</b> file should be generated with the <b>auto_mkindex</b> command. If <i>cmd</i> is found in an index file, then the appropriate script is evaluated to create the command. The <b>auto_load</b> command returns 1 if <i>cmd</i> was successfully created. The command returns 0 if there was no index entry for <i>cmd</i> or if the script did not actually define <i>cmd</i> (e.g. because index information is out of date). If an error occurs while processing the script, then that error is returned. <b>Auto_load</b> only reads the index information once and saves it in the array <b>auto_index</b>; future calls to <b>auto_load</b> check for <i>cmd</i> in the array rather than re-reading the index files. The cached index information may be deleted with the command <b>auto_reset</b>. This will force the next <b>auto_load</b> command to reload the index database from disk.</dd>
</dl> <p>It is not normally necessary to call this command directly; the default <b>unknown</b> handler will do so.</p> <dl> 
<dt><b>auto_mkindex </b><i>dir pattern pattern ...</i></dt> 
<dd>Generates an index suitable for use by <b>auto_load</b>. The command searches <i>dir</i> for all files whose names match any of the <i>pattern</i> arguments (matching is done with the <b>glob</b> command), generates an index of all the Tcl command procedures defined in all the matching files, and stores the index information in a file named <b>tclIndex</b> in <i>dir</i>. If no pattern is given a pattern of <b>*.tcl</b> will be assumed. For example, the command</dd>
</dl>  <pre><b>auto_mkindex foo *.tcl</b></pre> <p>will read all the <b>.tcl</b> files in subdirectory <b>foo</b> and generate a new index file <b>foo/tclIndex</b>.</p>
<p><b>Auto_mkindex</b> parses the Tcl scripts by sourcing them into a child interpreter and monitoring the proc and namespace commands that are executed. Extensions can use the (undocumented) auto_mkindex_parser package to register other commands that can contribute to the auto_load index. You will have to read through auto.tcl to see how this works.</p>
<p><b>Auto_mkindex_old</b> (which has the same syntax as <b>auto_mkindex</b>) parses the Tcl scripts in a relatively unsophisticated way: if any line contains the word “<b>proc</b>” as its first characters then it is assumed to be a procedure definition and the next word of the line is taken as the procedure's name. Procedure definitions that do not appear in this way (e.g. they have spaces before the <b>proc</b>) will not be indexed. If your script contains “dangerous” code, such as global initialization code or procedure names with special characters like <b>$</b>, <b>*</b>, <b>[</b> or <b>]</b>, you are safer using <b>auto_mkindex_old</b>.</p> <dl> 
<dt><b>auto_reset</b></dt> 
<dd>Destroys all the information cached by <b>auto_execok</b> and <b>auto_load</b>. This information will be re-read from disk the next time it is needed. <b>Auto_reset</b> also deletes any procedures listed in the auto-load index, so that fresh copies of them will be loaded the next time that they are used.</dd> 
<dt><b>auto_qualify </b><i>command namespace</i></dt> 
<dd>Computes a list of fully qualified names for <i>command</i>. This list mirrors the path a standard Tcl interpreter follows for command lookups: first it looks for the command in the current namespace, and then in the global namespace. Accordingly, if <i>command</i> is relative and <i>namespace</i> is not <b>::</b>, the list returned has two elements: <i>command</i> scoped by <i>namespace</i>, as if it were a command in the <i>namespace</i> namespace; and <i>command</i> as if it were a command in the global namespace. Otherwise, if either <i>command</i> is absolute (it begins with <b>::</b>), or <i>namespace</i> is <b>::</b>, the list contains only <i>command</i> as if it were a command in the global namespace.</dd>
</dl> <p><b>Auto_qualify</b> is used by the auto-loading facilities in Tcl, both for producing auto-loading indexes such as <i>pkgIndex.tcl</i>, and for performing the actual auto-loading of functions at runtime.</p> <dl> 
<dt><b>tcl_findLibrary </b><i>basename version patch initScript enVarName varName</i></dt> 
<dd>This is a standard search procedure for use by extensions during their initialization. They call this procedure to look for their script library in several standard directories. The last component of the name of the library directory is normally <i>basenameversion</i> (e.g., tk8.0), but it might be “library” when in the build hierarchies. The <i>patch</i> argument is not used. The <i>initScript</i> file will be sourced into the interpreter once it is found. The directory in which this file is found is stored into the global variable <i>varName</i>. If this variable is already defined (e.g., by C code during application initialization) then no searching is done. Otherwise the search looks in these directories: the directory named by the environment variable <i>enVarName</i>; relative to the Tcl library directory; relative to the executable file in the standard installation bin or bin/<i>arch</i> directory; relative to the executable file in the current build tree; relative to the executable file in a parallel build tree.</dd> 
<dt><b>parray </b><i>arrayName</i> ?<i>pattern</i>?</dt> 
<dd>Prints on standard output the names and values of all the elements in the array <i>arrayName</i>, or just the names that match <i>pattern</i> (using the matching rules of <b>string match</b>) and their values if <i>pattern</i> is given. <i>ArrayName</i> must be an array accessible to the caller of <b>parray</b>. It may be either local or global.</dd>
</dl> <p>For example, to print the contents of the <b>tcl_platform</b> array, do:</p>
 <pre><b>parray</b> tcl_platform</pre> <h3>WORD BOUNDARY HELPERS</h3>
<p>These procedures are mainly used internally by Tk.</p>
<dl> 
<dt><b>tcl_endOfWord </b><i>str start</i></dt> 
<dd>Returns the index of the first end-of-word location that occurs after a starting index <i>start</i> in the string <i>str</i>. An end-of-word location is defined to be the first non-word character following the first word character after the starting point. Returns -1 if there are no more end-of-word locations after the starting point. See the description of <b>tcl_wordchars</b> and <b>tcl_nonwordchars</b> below for more details on how Tcl determines which characters are word characters.</dd> 
<dt><b>tcl_startOfNextWord </b><i>str start</i></dt> 
<dd>Returns the index of the first start-of-word location that occurs after a starting index <i>start</i> in the string <i>str</i>. A start-of-word location is defined to be the first word character following a non-word character. Returns -1 if there are no more start-of-word locations after the starting point.</dd>
</dl> <p>For example, to print the indices of the starts of each word in a string according to platform rules:</p>
 <pre>set theString &quot;The quick brown fox&quot;
for {set idx 0} {$idx &gt;= 0} {
        set idx [<b>tcl_startOfNextWord</b> $theString $idx]} {
    puts &quot;Word start index: $idx&quot;
}</pre> <dl> 
<dt><b>tcl_startOfPreviousWord </b><i>str start</i></dt> 
<dd>Returns the index of the first start-of-word location that occurs before a starting index <i>start</i> in the string <i>str</i>. Returns -1 if there are no more start-of-word locations before the starting point.</dd> 
<dt><b>tcl_wordBreakAfter </b><i>str start</i></dt> 
<dd>Returns the index of the first word boundary after the starting index <i>start</i> in the string <i>str</i>. Returns -1 if there are no more boundaries after the starting point in the given string. The index returned refers to the second character of the pair that comprises a boundary.</dd> 
<dt><b>tcl_wordBreakBefore </b><i>str start</i></dt> 
<dd>Returns the index of the first word boundary before the starting index <i>start</i> in the string <i>str</i>. Returns -1 if there are no more boundaries before the starting point in the given string. The index returned refers to the second character of the pair that comprises a boundary.</dd>
</dl> <h2>VARIABLES</h2>
<p>The following global variables are defined or used by the procedures in the Tcl library. They fall into two broad classes, handling unknown commands and packages, and determining what are words.</p> <h3>AUTOLOADING AND PACKAGE MANAGEMENT VARIABLES</h3>
<dl> 
<dt><b>auto_execs</b></dt> 
<dd>Used by <b>auto_execok</b> to record information about whether particular commands exist as executable files.</dd>
</dl> <p>Not normally usefully accessed directly by user code.</p> <dl> 
<dt><b>auto_index</b></dt> 
<dd>Used by <b>auto_load</b> to save the index information read from disk.</dd>
</dl> <p>Not normally usefully accessed directly by user code.</p> <dl> 
<dt><b>auto_noexec</b></dt> 
<dd>If set to any value, then <b>unknown</b> will not attempt to auto-exec any commands.</dd> 
<dt><b>auto_noload</b></dt> 
<dd>If set to any value, then <b>unknown</b> will not attempt to auto-load any commands.</dd> 
<dt><b>auto_path</b></dt> 
<dd>If set, then it must contain a valid Tcl list giving directories to search during auto-load operations (including for package index files when using the default <b>package unknown</b> handler). This variable is initialized during startup to contain, in order: the directories listed in the <b>TCLLIBPATH</b> environment variable, the directory named by the <b>tcl_library</b> global variable, the parent directory of <b>tcl_library</b>, the directories listed in the <b>tcl_pkgPath</b> variable. Additional locations to look for files and package indices should normally be added to this variable using <b>lappend</b>.</dd>
</dl> <p>For example, to add the <i>lib</i> directory next to the running script, you would do:</p>
 <pre>lappend <b>auto_path</b> [file dirname [info script]]/lib</pre> <p>Note that if the script uses <b>cd</b>, it is advisable to ensure that entries on the <b>auto_path</b> are <b>file normalize</b>d.</p> <dl> 
<dt><b>env(TCL_LIBRARY)</b></dt> 
<dd>If set, then it specifies the location of the directory containing library scripts (the value of this variable will be assigned to the <b>tcl_library</b> variable and therefore returned by the command <b>info library</b>). If this variable is not set then a default value is used.</dd>
</dl> <p>Use of this environment variable is not recommended outside of testing. Tcl installations should already know where to find their own script files, as the value is baked in during the build or installation.</p> <dl> 
<dt><b>env(TCLLIBPATH)</b></dt> 
<dd>If set, then it must contain a valid Tcl list giving directories to search during auto-load operations. Directories must be specified in Tcl format, using “/” as the path separator, regardless of platform. This variable is only used when initializing the <b>auto_path</b> variable.</dd>
</dl> <p>A key consequence of this variable is that it gives a way to let the user of a script specify the list of places where that script may use <b>package require</b> to read packages from. It is not normally usefully settable within a Tcl script itself <i>except</i> to influence where other interpreters load from (whether made with <b>interp create</b> or launched as their own threads or subprocesses).</p> <h3>WORD BOUNDARY DETERMINATION VARIABLES</h3>
<p>These variables are only used in the <b>tcl_endOfWord</b>, <b>tcl_startOfNextWord</b>, <b>tcl_startOfPreviousWord</b>, <b>tcl_wordBreakAfter</b>, and <b>tcl_wordBreakBefore</b> commands.</p>
<dl> 
<dt><b>tcl_nonwordchars</b></dt> 
<dd>This variable contains a regular expression that is used by routines like <b>tcl_endOfWord</b> to identify whether a character is part of a word or not. If the pattern matches a character, the character is considered to be a non-word character. On Windows platforms, spaces, tabs, and newlines are considered non-word characters. Under Unix, everything but numbers, letters and underscores are considered non-word characters.</dd> 
<dt><b>tcl_wordchars</b></dt> 
<dd>This variable contains a regular expression that is used by routines like <b>tcl_endOfWord</b> to identify whether a character is part of a word or not. If the pattern matches a character, the character is considered to be a word character. On Windows platforms, words are comprised of any character that is not a space, tab, or newline. Under Unix, words are comprised of numbers, letters or underscores.</dd>
</dl> <h2>SEE ALSO</h2>
<p>env(3tcl), info(3tcl), re_syntax(3tcl)</p> <h2>KEYWORDS</h2>
<p>auto-exec, auto-load, library, unknown, word, whitespace</p>
