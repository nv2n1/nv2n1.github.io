---

title: "clisp(1)"
name: "clisp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clisp/"
description: "clisp – ANSI[38] Common Lisp[1] compiler, interpreter and debugger."
---

<p>clisp – <b>ANSI</b>[38] <b></b><b>Common Lisp</b>[1] compiler, interpreter and debugger.</p> <h2>SYNOPSIS</h2>
<pre><code>clisp [[-h] | [--help]] [--version] [--license] [-help-image] [-B lisp-lib-dir] [-b] [-K linking-set] [-M mem-file] [-m memory-size] [-L language] [-N locale-dir] [-Edomain encoding] [[-q] | [--quiet] | [--silent] | [-v] | [--verbose]] [-on-error action] [-repl] [-w] [-I] [-disable-readline] [[-ansi] | [-traditional]] [-modern] [-p package] [-C] [-norc] [-lp directory...] [-i init-file...] [-c [-l] lisp-file [-o output-file]...] [-x expressions...] [lisp-file [argument...]]</code></pre><h2>DESCRIPTION</h2>
<p>Invokes the <b></b><b>Common Lisp</b>[1] interpreter and compiler.</p> <h3>Interactive Mode</h3>
<p>When called without batch arguments, executes the <b>read-eval-print loop</b>[2], in which expressions are in turn</p>

<p>•<b></b><b>READ</b>[3] from the standard input,</p>

<p>•<b></b><b>EVAL</b>[4]uated by the lisp interpreter,</p>

<p>•and their results are <b></b><b>PRINT</b>[5]ed to the standard output.</p> <h3>Non-Interactive (Batch) Mode</h3>
<p>Invoked with <b>-c</b>, compiles the specified lisp files to a platform-independent bytecode which can be executed more efficiently.</p>
<p>Invoked with <b>-x</b>, executes the specified lisp expressions.</p>
<p>Invoked with <b></b><i>lisp-file</i>, runs the specified lisp file.</p>
<p>Batch mode activates the <b>-q</b> option.</p> <h2>OPTIONS</h2>
<p><b>-h</b> <br/> <b>--help</b></p>
<p>Displays a help message on how to invoke <b></b><b>CLISP</b>[6].</p>
<p><b>--version</b></p>
<p>Displays the <b></b><b>CLISP</b>[6] version number, as given by the function <b></b><b>LISP-IMPLEMENTATION-VERSION</b>[7], the value of the variable <i>*FEATURES*</i>, as well some other information.</p>
<p><b>--license</b></p>
<p>Displays a summary of the licensing information, the <b>GNU</b>[8] <b>GPL</b>[9].</p>
<p><b>-help-image</b></p>
<p>Displays information about the memory image being invoked: whether is it suitable for scripting as well as the <b>:DOCUMENTATION</b> supplied to <b>EXT:SAVEINITMEM</b>.</p>
<p><b>-B</b> <i>lisp-lib-dir</i></p>
<p>Specifies the installation directory. This is the directory containing the linking sets and other data files. This option is normally not necessary, because the installation directory is already built-in into the <b>clisp</b> executable. Directory <i>lisp-lib-dir</i> can be changed dynamically using the <b>SYMBOL-MACRO</b>[10] <i>CUSTOM:*LIB-DIRECTORY*</i>.</p>
<p><b>-b</b></p>
<p>Print the installation directory and exit immediately. The namestring of <i>CUSTOM:*LIB-DIRECTORY*</i> is printed without any quotes. This is mostly useful in module Makefiles, see, e.g., modules/syscalls/Makefile.in (file in the CLISP sources).</p>
<p><b>-K</b> <i>linking-set</i></p>
<p>Specifies the linking set to be run. This is a directory (relative to the <i>lisp-lib-dir</i>) containing at least a main executable (runtime) and an initial memory image. Possible values are</p><p><b>base</b></p>
<p>the core <b></b><b>CLISP</b>[6]</p>
<p><b>full</b></p>
<p>core plus all the modules with which this installation was built, see Section 32.2, “External Modules”.</p>
<p>The default is <b>base</b>.</p> <p><b>-M</b> <i>mem-file</i></p>
<p>Specifies the initial memory image. This must be a memory dump produced by the <b>EXT:SAVEINITMEM</b> function by this <b>clisp</b> runtime. It may have been compressed using <b>GNU</b>[8] <b></b><b>gzip</b>[11].</p>
<p><b>-m</b> <i>memory-size</i></p>
<p>Sets the amount of memory <b></b><b>CLISP</b>[6] tries to grab on startup. The amount may be given as</p><p><i>n</i> <br/> <i>n</i><b>B</b></p>
<p>measured in bytes</p>
<p><i>n</i> <br/> <i>n</i><b>W</b></p>
<p>measured in machine words (4×<i>n</i> on 32-bit platforms, 8×<i>n</i> on 64-bit platforms)</p>
<p><i>n</i><b>K</b> <br/> <i>n</i><b>KB</b></p>
<p>measured in kilobytes</p>
<p><i>n</i><b>KW</b></p>
<p>measured in kilowords</p>
<p><i>n</i><b>M</b> <br/> <i>n</i><b>MB</b></p>
<p>measured in megabytes</p>
<p><i>n</i><b>MW</b></p>
<p>measured in megawords</p>
<p>The default is 3 megabytes. The argument is constrained above 100 KB.</p>
<p>This version of <b></b><b>CLISP</b>[6] eventually uses the entire <i>memory-size</i>.</p> <p><b>-L</b> <i>language</i></p>
<p>Specifies the language <b></b><b>CLISP</b>[6] uses to communicate with the user. This may be one of <b>english</b>, <b>german</b>, <b>french</b>, <b>spanish</b>, <b>dutch</b>, <b>russian</b>, <b>danish</b>. Other languages may be specified through the <b>environment variable</b>[12] <b>LANG</b>, provided the corresponding message catalog is installed. The language may be changed dynamically using the <b>SYMBOL-MACRO</b>[10] <i>CUSTOM:*CURRENT-LANGUAGE*</i>.</p>
<p><b>-N</b> <i>locale-dir</i></p>
<p>Specifies the base directory of locale files. <b></b><b>CLISP</b>[6] will search its message catalogs in <i>locale-dir</i>/<i>language</i>/LC_MESSAGES/clisp.mo. This directory may be changed dynamically using the <b>SYMBOL-MACRO</b>[10] <i>CUSTOM:*CURRENT-LANGUAGE*</i>.</p>
<p><b>-E</b><b></b><i>domain</i><b> </b><b></b><i>encoding</i></p>
<p>Specifies the encoding used for the given domain, overriding the default which depends on the <b>environment variable</b>[12]s <b>LC_ALL</b>, <b>LC_CTYPE</b>, <b>LANG</b>. <i>domain</i> can be</p><p><b>file</b></p>
<p>affecting <i>CUSTOM:*DEFAULT-FILE-ENCODING*</i></p>
<p><b>pathname</b></p>
<p>affecting <i>CUSTOM:*PATHNAME-ENCODING*</i></p>
<p><b>terminal</b></p>
<p>affecting <i>CUSTOM:*TERMINAL-ENCODING*</i></p>
<p><b>foreign</b></p>
<p>affecting <i>CUSTOM:*FOREIGN-ENCODING*</i></p>
<p><b>misc</b></p>
<p>affecting <i>CUSTOM:*MISC-ENCODING*</i></p>
<p><i>blank</i></p>
<p>affecting all of the above.</p>

<p><br/>
<b>Warning</b>
<br/>
Note that the values of these <b>SYMBOL-MACRO</b>[10]s that have been saved in a memory image are ignored: these <b>SYMBOL-MACRO</b>[10]s are reset based on the OS environment <b>after</b> the memory image is loaded. You have to use the RC file, <i>CUSTOM:*INIT-HOOKS*</i> or init function to set them on startup, but it is best to set the aforementioned <b>environment variable</b>[12]s appropriately for consistency with other programs. See Section 31.1, “Customizing CLISP Process Initialization and Termination”.</p> <p><b>-q</b> <br/> <b>--quiet</b> <br/> <b>--silent</b> <br/> <b>-v</b> <br/> <b>--verbose</b></p>
<p>Change verbosity level: by default, <b></b><b>CLISP</b>[6] displays a banner at startup and a good-bye message when quitting, and initializes <b></b><i>*LOAD-VERBOSE*</i>[13] and <b></b><i>*COMPILE-VERBOSE*</i>[14] to <b></b><b>T</b>[15], and <b></b><i>*LOAD-PRINT*</i>[13] and <b></b><i>*COMPILE-PRINT*</i>[14] to <b></b><b>NIL</b>[16], as per [ANSI CL standard]. The first <b>-q</b> removes the banner and the good-bye message, the second sets variables <b></b><i>*LOAD-VERBOSE*</i>[13], <b></b><i>*COMPILE-VERBOSE*</i>[14] and <i>CUSTOM:*SAVEINITMEM-VERBOSE*</i> to <b></b><b>NIL</b>[16]. The first <b>-v</b> sets variables <i>CUSTOM:*REPORT-ERROR-PRINT-BACKTRACE*</i>, <b></b><i>*LOAD-PRINT*</i>[13] and <b></b><i>*COMPILE-PRINT*</i>[14] to <b></b><b>T</b>[15], the second sets <i>CUSTOM:*LOAD-ECHO*</i> to <b></b><b>T</b>[15]. These settings affect the output produced by <b>-i</b> and <b>-c</b> options. Note that these settings persist into the <b>read-eval-print loop</b>[2]. Repeated <b>-q</b> and <b>-v</b> cancel each other, e.g., <b>-q -q -v -v -v</b> is equivalent to <b>-v</b>.</p>
<p><b>-on-error</b> <i>action</i></p>
<p>Establish global error handlers, depending on <i>action</i>:</p><p>appease</p>
<p><b>continuable</b>[17] <b>ERROR</b>[18]s are turned into <b>WARNING</b>[19]s (with <b>EXT:APPEASE-CERRORS</b>) other <b>ERROR</b>[18]s are handled in the default way</p>
<p>debug</p>
<p><b>ERROR</b>[18]s <b></b><b>INVOKE-DEBUGGER</b>[20] (the normal <b>read-eval-print loop</b>[2] behavior), disables batch mode imposed by <b>-c</b>, <b>-x</b>, and <b></b><i>lisp-file</i>,</p>
<p>abort</p>
<p><b>continuable</b>[17] <b>ERROR</b>[18]s are appeased, other <b>ERROR</b>[18]s are <b></b><b>ABORT</b>[21]ed with <b>EXT:ABORT-ON-ERROR</b></p>
<p>exit</p>
<p><b>continuable</b>[17] <b>ERROR</b>[18]s are appeased, other <b>ERROR</b>[18]s terminate <b></b><b>CLISP</b>[6] with <b>EXT:EXIT-ON-ERROR</b> (the normal batch mode behavior).</p>
<p>See also <b>EXT:SET-GLOBAL-HANDLER</b>.</p> <p><b>-repl</b></p>
<p>Start an interactive <b>read-eval-print loop</b>[2] after processing the <b>-c</b>, <b>-x</b>, and <b></b><i>lisp-file</i> options and on any <b>ERROR</b>[18] <b></b><b>SIGNAL</b>[22]ed during that processing.</p><p>Disables batch mode.</p> <p><b>-w</b></p>
<p>Wait for a keypress after program termination.</p>
<p><b>-I</b></p>
<p>Interact better with <b>Emacs</b>[23] (useful when running <b></b><b>CLISP</b>[6] under <b>Emacs</b>[23] using <b>SLIME</b>[24], <b>ILISP</b>[25] et al). With this option, <b></b><b>CLISP</b>[6] interacts in a way that <b>Emacs</b>[23] can deal with:</p>
<p>•unnecessary prompts are not suppressed.</p>

<p>•The <b>GNU</b>[8] <b>readline</b>[26] library treats TAB (see TAB key) as a normal self-inserting character (see Q: A.4.6).</p> <p><b>-disable-readline</b></p>
<p>Do not use <b>GNU</b>[8] <b>readline</b>[26] even when it has been linked against. This can be used if one wants to paste non-<b></b><i>ASCII</i>[27] characters, or when <b>GNU</b>[8] <b>readline</b>[26] misbehaves due to installation (different versions on the build and install machines) or setup (bad <b>TERM</b> <b>environment variable</b>[12] value) issues.</p>
<p><b>-ansi</b></p>
<p>Comply with the [ANSI CL standard] specification even where <b></b><b>CLISP</b>[6] has been traditionally different by setting the <b>SYMBOL-MACRO</b>[10] <i>CUSTOM:*ANSI*</i> to <b></b><b>T</b>[15].</p>
<p><b>-traditional</b></p>
<p>Traditional: reverses the residual effects of <b>-ansi</b> in the saved memory image.</p>
<p><b>-modern</b></p>
<p>Provides a modern view of symbols: at startup the <b></b><i>*PACKAGE*</i>[28] variable will be set to the “CS-COMMON-LISP-USER” package, and the <b></b><i>*PRINT-CASE*</i>[29] will be set to <b>:DOWNCASE</b>. This has the effect that symbol lookup is case-sensitive (except for keywords and old-style packages) and that keywords and uninterned symbols are printed with lower-case preferrence. See Section 11.5, “Package Case-Sensitivity”.</p>
<p><b>-p</b> <i>package</i></p>
<p>At startup the value of the variable <b></b><i>*PACKAGE*</i>[28] will be set to the package named <i>package</i>. The default is the value of <b></b><i>*PACKAGE*</i>[28] when the image was saved, normally <b>“COMMON-LISP-USER”</b>[30].</p>
<p><b>-C</b></p>
<p>Compile when loading: at startup the value of the variable <i>CUSTOM:*LOAD-COMPILING*</i> will be set to <b></b><b>T</b>[15]. Code being <b></b><b>LOAD</b>[31]ed will then be <b></b><b>COMPILE</b>[32]d on the fly. This results in slower loading, but faster execution.</p>
<p><b>-norc</b></p>
<p>Normally <b></b><b>CLISP</b>[6] loads the user <b>“run control” (RC)</b>[33] file on startup (this happens <b>after</b> the <b>-C</b> option is processed). The file loaded is .clisprc.lisp or .clisprc.fas in the home directory <b></b><b>USER-HOMEDIR-PATHNAME</b>[34], whichever is newer. This option, <b>-norc</b>, prevents loading of the RC file.</p>
<p><b>-lp</b> <i>directory</i></p>
<p>Specifies directories to be added to <i>CUSTOM:*LOAD-PATHS*</i> at startup. This is done <b>after</b> loading the RC file (so that it does not override the command-line option) but <b>before</b> loading the init-files specified by the <b>-i</b> options (so that the init-files will be searched for in the specified directories). Several <b>-lp</b> options can be given; all the specified directories will be added.</p>
<p><b>-i</b> <i>init-file</i></p>
<p>Specifies initialization files to be <b></b><b>LOAD</b>[31]ed at startup. These should be lisp files (source or compiled). Several <b>-i</b> options can be given; all the specified files will be loaded in order.</p>
<p><b>-c</b> <i>lisp-file</i></p>
<p>Compiles the specified <i>lisp-file</i>s to bytecode (*.fas). The compiled files can then be <b></b><b>LOAD</b>[31]ed instead of the sources to gain efficiency.</p><p>Imposes batch mode.</p> <p><b>-o</b> <i>outputfile</i></p>
<p>Specifies the output file or directory for the compilation of the last specified <i>lisp-file</i>.</p>
<p><b>-l</b></p>
<p>Produce a bytecode <b></b><b>DISASSEMBLE</b>[35] listing (*.lis) of the files being compiled. Useful only for debugging. See Section 24.1, “Function COMPILE-FILE” for details.</p>
<p><b>-x</b> <i>expressions</i></p>
<p>Executes a series of arbitrary expressions instead of a <b>read-eval-print loop</b>[2]. The values of the expressions will be output to <b></b><i>*STANDARD-OUTPUT*</i>[36]. Due to the argument processing done by the shell, the <i>expressions</i> must be enclosed in double quotes, and double quotes and backslashes must be escaped with backslashes.</p><p>Imposes batch mode.</p> <p><i>lisp-file</i> [ <i>argument</i> ... ]</p>
<p>Loads and executes a <i>lisp-file</i>, as described in Section 32.6.2, “Scripting with CLISP”. There will be no <b>read-eval-print loop</b>[2]. Before <i>lisp-file</i> is loaded, the variable <i>EXT:*ARGS*</i> will be bound to a list of strings, representing the <i>argument</i>s. The first line of <i>lisp-file</i> may start with <b>#!</b>, thus permitting <b></b><b>CLISP</b>[6] to be used as a script interpreter. If <i>lisp-file</i> is <b>-</b>, the <b></b><i>*STANDARD-INPUT*</i>[36] is used instead of a file.</p><p>This option is <i>disabled</i> if the memory image was created by <b>EXT:SAVEINITMEM</b> with <b></b><b>NIL</b>[16] <b>:SCRIPT</b> argument. In that case the <b>LIST</b>[37] <i>EXT:*ARGS*</i> starts with <i>lisp-file</i>.</p>
<p>This option must be the last one.</p>
<p>No RC file will be executed.</p>
<p>Imposes batch mode.</p> <p>As usual, <b>--</b> stops option processing and places all remaining command line arguments into <i>EXT:*ARGS*</i>.</p> <h2>LANGUAGE REFERENCE</h2>
<p>The language implemented is <b>ANSI[39]</b>[38] <b></b><b>Common Lisp</b>[1]. The implementation mostly conforms to the ANSI Common Lisp standard, see Section 31.10, “Maximum ANSI CL compliance”. [ANSI CL] ANSI CL standard1994. ANSI[40] INCITS 226-1994 (R1999) <br/> Information Technology - Programming Language - Common Lisp <br/> [formerly ANSI X3.226-1994 (R1999)].</p> <h2>COMMAND LINE USER ENVIRONMENT</h2>
<p><b>help</b></p>
<p>get context-sensitive on-line help, see Chapter 25, Environment chap-25.</p>
<p>(<b>APROPOS</b> <i>name</i>)</p>
<p>list the <b>SYMBOL</b>[41]s matching <i>name</i>.</p>
<p>(<b>DESCRIBE</b> <i>symbol</i>)</p>
<p>describe the <i>symbol</i>.</p>
<p>(exit) <br/> (quit) <br/> (bye)</p>
<p>quit <b></b><b>CLISP</b>[6].</p>
<p>EOF (Control+D on <b></b><b>UNIX</b>[42])</p>
<p>leave the current level of the <b>read-eval-print loop</b>[2] (see also Section 1.1, “Special Symbols sec_1-4-1-3”).</p>
<p>arrow keys</p>
<p>for editing and viewing the input history, using the <b>GNU</b>[8] <b>readline</b>[26] library.</p>
<p>TAB key</p>
<p>Context sensitive:</p>
<p>•If you are in the “function position” (in the first symbol after an opening paren or in the first symbol after a <b>#'</b>[44]), the completion is limited to the symbols that name functions.</p>

<p>•If you are in the &quot;filename position&quot; (inside a string after <b>#P</b>[45]), the completion is done across file names, <b>GNU</b>[8] <b>bash</b>[46]-style.</p>

<p>•If you have not typed anything yet, you will get a help message, as if by the <b>help</b> command.</p>

<p>•If you have not started typing the next symbol (i.e., you are at a whitespace), the current function or macro is <b>DESCRIBE</b>d.</p>

<p>•Otherwise, the symbol you are currently typing is completed.</p>
 <h2>USING AND EXTENDING CLISP</h2>
<p><b></b><b>Common Lisp</b>[1] is a <i>programmable</i> programming language. —<b>John Foderaro</b>[47]</p>
<p>When <b></b><b>CLISP</b>[6] is invoked, the runtime loads the initial memory image and outputs the prompt; at which one can start typing <b></b><b>DEFVAR</b>[48]s, <b></b><b>DEFUN</b>[49]s and <b></b><b>DEFMACRO</b>[50]s.</p>
<p>To avoid having to re-enter the same definitions by hand in every session, one can create a lisp file with all the variables, functions, macros, etc.; (optionally) compile it with <b></b><b>COMPILE-FILE</b>[51]; and <b></b><b>LOAD</b>[31] it either by hand or from the RC file; or save a memory image to avoid the <b></b><b>LOAD</b>[31] overhead.</p>
<p>However, sometimes one needs to use some functionality implemented in another language, e.g., call a <b></b><b>C</b>[52] library function. For that one uses the Foreign Function Interface and/or the External Modules facility. Finally, the truly adventurous ones might delve into Extending the Core.</p> <h2>FILES</h2>
<p><b>clisp</b> <br/> <b>clisp.exe</b></p>
<p>startup driver (an executable or, rarely, a shell script) which remembers the location of the runtime and starts it with the appropriate arguments</p>
<p>lisp.run <br/> lisp.exe</p>
<p>main executable (runtime) - the part of <b></b><b>CLISP</b>[6] implemented in <b></b><b>C</b>[52].</p>
<p>lispinit.mem</p>
<p>initial memory image (the part of <b></b><b>CLISP</b>[6] implemented in lisp)</p>
<p>config.lisp</p>
<p>site-dependent configuration (should have been customized before <b></b><b>CLISP</b>[6] was built); see Section 31.12, “Customizing CLISP behavior”</p>
<p>*.lisp</p>
<p>lisp source</p>
<p>*.fas</p>
<p>lisp code, compiled by <b></b><b>CLISP</b>[6]</p>
<p>*.lib</p>
<p>lisp source library information, generated by <b>COMPILE-FILE</b>, see Section 24.3, “Function REQUIRE”.</p>
<p>*.c</p>
<p>C code, compiled from lisp source by <b></b><b>CLISP</b>[6] (see Section 32.3, “The Foreign Function Call Facility”)</p>
<p>For the <b></b><b>CLISP</b>[6] source files, see Chapter 34, The source files of CLISP.</p> <h2>ENVIRONMENT</h2>
<p>All <b>environment variable</b>[12]s that <b></b><b>CLISP</b>[6] uses are read at most once.</p>
<p><b>CLISP_LANGUAGE</b></p>
<p>specifies the language <b></b><b>CLISP</b>[6] uses to communicate with the user. The legal values are identical to those of the <b>-L</b> option which can be used to override this <b>environment variable</b>[12].</p>
<p><b>LC_CTYPE</b></p>
<p>specifies the locale which determines the character set in use. The value can be of the form <b></b><i>language</i> or <b></b><i>language</i><b>_</b><b></b><i>country</i> or <b></b><i>language</i><b>_</b><b></b><i>country</i><b>.</b><b></b><i>charset</i>, where <i>language</i> is a two-letter ISO 639 language code (lower case), <i>country</i> is a two-letter ISO 3166 country code (upper case). <i>charset</i> is an optional character set specification, and needs normally not be given because the character set can be inferred from the language and country. This <b>environment variable</b>[12] can be overridden with the <b>-Edomain encoding</b> option.</p>
<p><b>LANG</b></p>
<p>specifies the language <b></b><b>CLISP</b>[6] uses to communicate with the user, unless it is already specified through the <b>environment variable</b>[12] <b>CLISP_LANGUAGE</b> or the <b>-L</b> option. It also specifies the locale determining the character set in use, unless already specified through the <b>environment variable</b>[12] <b>LC_CTYPE</b>. The value may begin with a two-letter ISO 639 language code, for example <b>en</b>, <b>de</b>, <b>fr</b>.</p>
<p><b>HOME</b> <br/> <b>USER</b></p>
<p>used for determining the value of the function <b></b><b>USER-HOMEDIR-PATHNAME</b>[34].</p>
<p><b>SHELL</b> <br/> <b>COMSPEC</b></p>
<p>is used to find the interactive command interpreter called by <b>EXT:SHELL</b>.</p>
<p><b>TERM</b></p>
<p>determines the screen size recognized by the pretty printer.</p>
<p><b>ORGANIZATION</b></p>
<p>for <b></b><b>SHORT-SITE-NAME</b>[53] and <b></b><b>LONG-SITE-NAME</b>[53] in config.lisp.</p>
<p><b>CLHSROOT</b></p>
<p>for <b>CUSTOM:CLHS-ROOT</b> in config.lisp.</p>
<p><b>IMPNOTES</b></p>
<p>for <b>CUSTOM:IMPNOTES-ROOT</b> in config.lisp.</p>
<p><b>EDITOR</b></p>
<p>for <b>editor-name</b> in config.lisp.</p>
<p><b>LOGICAL_HOST_</b><b></b><i>host</i><b>_FROM</b> <br/> <b>LOGICAL_HOST_</b><b></b><i>host</i><b>_TO</b> <br/> <b>LOGICAL_HOST_</b><b></b><i>host</i></p>
<p>for <i>CUSTOM:*LOAD-LOGICAL-PATHNAME-TRANSLATIONS-DATABASE*</i></p> <h2>INPUT AND OUTUT</h2>
<p>See Section 21.1.1, “Initialization of Standard Streams”.</p> <h2>SEE ALSO</h2>
<p>CLISP impnotes</p>
<p>clisp-link(1)</p>
<p><b></b><b>CMU CL</b>[54] - <b>cmucl</b>(1)</p>
<p><b></b><b>SBCL</b>[55] - <b><a href="/docs/linux/man/1-sbcl/">sbcl</a></b>(1)</p>
<p><b>Emacs</b>[23] - <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1)</p> <h2>BUGS</h2>
<p>When you encounter a bug in <b></b><b>CLISP</b>[6] or in its documentation (this manual page or CLISP impnotes), please report it to the <b></b><b>CLISP</b>[6] <b>SourceForge bug tracker</b>[56]. Login, either to your <b>SourceForge</b>[57] account, or to your <b>OpenID</b>[58] account. Then click the &quot;Create Ticket&quot; link on the left-hand side.</p>
<p><i>Before</i> submitting a bug report, please take the following basic steps to make the report more useful:</p>

<p>1.Unless your bug is locale-specific, please set your locale to en. You <i>cannot</i> assume that <b></b><b>CLISP</b>[6] maintainers understand a language other than <b>English</b>[59], even though, historically, few <b></b><b>CLISP</b>[6] maintainers spoke English natively.</p>

<p>2.Do a clean build (remove your build directory and build <b></b><b>CLISP</b>[6] with <b>./configure --cbcx build</b> or at least do a <b>make distclean</b> before <b>make</b>).</p>

<p>3.If you are reporting a “hard crash” (segmentation fault, bus error, core dump etc), please do <b>./configure </b><b></b><b>--with-debug</b><b> --cbcx build-g ; cd build-g; gdb lisp.run</b>, then load the appropriate linking set by either <b>base</b> or <b>full</b> <b></b><b>gdb</b>[60] command, and report the backtrace (see also Q: A.1.1.10).</p>

<p>4.If you are using pre-built binaries and experience a hard crash, the problem is likely to be in the incompatibilities between the platform on which the binary was built and yours; please try compiling the sources and report the problem if it persists.</p>
<p>When submitting a bug report, please specify the following information:</p>

<p>1.What is your platform (<b>uname -a</b> on a <b></b><b>UNIX</b>[42] system)?</p>

<p>2.Please supply the full output (copy and paste) of all the error messages.</p>

<p>3.Please provide detailed instructions on how to reproduce the problem.</p>

<p>4.Where did you get the <b></b><b>CLISP</b>[6] sources or binaries? When? (Absolute dates, e.g., “2006-01-17”, are preferred over the relative ones, e.g., “2 days ago”. If you are using <b>Git</b>[61], please supply the output of <b>git rev-list --max-count=1 HEAD</b>).</p>

<p>5.If you are reporting a build failure:</p>
<p>1.What is your compiler version?</p>

<p>2.What is your <b>GNU</b>[8] <b>libc</b>[62] version (on <b>GNU</b>[8]/<b></b><i>Linux</i>[63])?</p>

<p>3.What is the version of each of the DEPENDENCIES (file in the CLISP sources)?</p>

<p>4.How did you run configure (file in the CLISP sources)? We need the options you used as well as the values of the <b>environment variable</b>[12]s</p><p><b>CC</b></p>
<p><b>CFLAGS</b></p>
<p><b>CPPFLAGS</b></p>
<p><b>LDFLAFS</b></p>
<p><b>LD_LIBRARY_PATH</b></p><p>.</p>

<p>5.Please attach all build logs.</p> 
<p>6.If you have a working <b></b><b>CLISP</b>[6], please supply the output of <b>clisp --version</b></p> <h2>PROJECTS</h2>
<p>•Enhance the compiler so that it can inline local functions.</p>

<p>•Embed <b></b><b>CLISP</b>[6] in <b>VIM</b>[64].</p> <h2>AUTHORS</h2>
<p><b>Bruno Haible</b> &lt;<b>http://www.haible.de/bruno/</b>&gt;</p>
<p>The original author and long-time maintainer.</p>
<p><b>Michael Stoll</b> &lt;<b>http://www.mathe2.uni-bayreuth.de/stoll/</b>&gt;</p>
<p>The original author.</p>
<p><b>Sam Steingold</b> &lt;<b>http://sds.podval.org/</b>&gt;</p>
<p>Co-maintainer since 1998.</p>
<p><b>Others</b></p>
<p>See <i>COPYRIGHT (file in the CLISP sources) </i> for the list of other contributors and the license.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992-2024 Bruno Haible <br/> Copyright © 1998-2018 Sam Steingold</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>Common Lisp</b></dd>
</dl>
<p>https://common-lisp.net</p>
<dl> 
<dt> 2.</dt> 
<dd>read-eval-print loop</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/sec_25-1-1</p>
<dl> 
<dt> 3.</dt> 
<dd><b>READ</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_readcm_re_g-whitespace.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>EVAL</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_eval.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b>PRINT</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_writecm_p_rintcm_princ.html</p>
<dl> 
<dt> 6.</dt> 
<dd><b>CLISP</b></dd>
</dl>
<p>http://clisp.org</p>
<dl> 
<dt> 7.</dt> 
<dd><b>LISP-IMPLEMENTATION-VERSION</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_lisp-impl_tion-version.html</p>
<dl> 
<dt> 8.</dt> 
<dd>GNU</dd>
</dl>
<p>https://www.gnu.org</p>
<dl> 
<dt> 9.</dt> 
<dd>GPL</dd>
</dl>
<p>https://www.gnu.org/copyleft/gpl.html</p>
<dl> 
<dt>10.</dt> 
<dd>SYMBOL-MACRO</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/mac_define-symbol-macro</p>
<dl> 
<dt>11.</dt> 
<dd><b>gzip</b></dd>
</dl>
<p>http://www.gzip.org/</p>
<dl> 
<dt>12.</dt> 
<dd>environment variable</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/basedefs/V1_chap08.html</p>
<dl> 
<dt>13.</dt> 
<dd><i>*LOAD-VERBOSE*</i></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/var_stload-pr_ad-verbosest.html</p>
<dl> 
<dt>14.</dt> 
<dd><i>*COMPILE-VERBOSE*</i></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/var_stcompile_le-verbosest.html</p>
<dl> 
<dt>15.</dt> 
<dd><b>T</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/convar_t.html</p>
<dl> 
<dt>16.</dt> 
<dd><b>NIL</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/convar_nil.html</p>
<dl> 
<dt>17.</dt> 
<dd>continuable</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/clhs/glo</p>
<dl> 
<dt>18.</dt> 
<dd>ERROR</dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/contyp_error.html</p>
<dl> 
<dt>19.</dt> 
<dd>WARNING</dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/contyp_warning.html</p>
<dl> 
<dt>20.</dt> 
<dd><b>INVOKE-DEBUGGER</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_invoke-debugger.html</p>
<dl> 
<dt>21.</dt> 
<dd><b>ABORT</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_abortcm_c_cm_use-value.html</p>
<dl> 
<dt>22.</dt> 
<dd><b>SIGNAL</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_signal.html</p>
<dl> 
<dt>23.</dt> 
<dd>Emacs</dd>
</dl>
<p>https://www.gnu.org/software/emacs/</p>
<dl> 
<dt>24.</dt> 
<dd>SLIME</dd>
</dl>
<p>https://common-lisp.net/project/slime/</p>
<dl> 
<dt>25.</dt> 
<dd>ILISP</dd>
</dl>
<p>https://sourceforge.net/projects/ilisp/</p>
<dl> 
<dt>26.</dt> 
<dd>readline</dd>
</dl>
<p>http://tiswww.case.edu/php/chet/readline/readline.html</p>
<dl> 
<dt>27.</dt> 
<dd><i>ASCII</i></dd>
</dl>
<p>https://en.wikipedia.org/wiki/ASCII</p>
<dl> 
<dt>28.</dt> 
<dd><i>*PACKAGE*</i></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/var_stpackagest.html</p>
<dl> 
<dt>29.</dt> 
<dd><i>*PRINT-CASE*</i></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/var_stprint-casest.html</p>
<dl> 
<dt>30.</dt> 
<dd>“COMMON-LISP-USER”</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/sec_11-1-2-2</p>
<dl> 
<dt>31.</dt> 
<dd><b>LOAD</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_load.html</p>
<dl> 
<dt>32.</dt> 
<dd><b>COMPILE</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_compile.html</p>
<dl> 
<dt>33.</dt> 
<dd>“run <br/> control” (RC)</dd>
</dl>
<p>http://www.faqs.org/docs/artu/ch10s03.html</p>
<dl> 
<dt>34.</dt> 
<dd><b>USER-HOMEDIR-PATHNAME</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_user-homedir-pathname.html</p>
<dl> 
<dt>35.</dt> 
<dd><b>DISASSEMBLE</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_disassemble.html</p>
<dl> 
<dt>36.</dt> 
<dd><i>*STANDARD-OUTPUT*</i></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/var_stdebug-i_ace-outputst.html</p>
<dl> 
<dt>37.</dt> 
<dd>LIST</dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/syscla_list.html</p>
<dl> 
<dt>38.</dt> 
<dd>ANSI</dd>
</dl>
<p>https://www.ansi.org/</p>
<dl> 
<dt>39.</dt> 
<dd>The American National Standards Institute</dd> 
<dt>40.</dt> 
<dd>ANSI</dd>
</dl>
<p>https://webstore.ansi.org</p>
<dl> 
<dt>41.</dt> 
<dd>SYMBOL</dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/syscla_symbol.html</p>
<dl> 
<dt>42.</dt> 
<dd><b>UNIX</b></dd>
</dl>
<p>http://www.unix.org/online.html</p>
<dl> 
<dt>43.</dt> 
<dd><i>Win32</i></dd>
</dl>
<p>https://winehq.org/</p>
<dl> 
<dt>44.</dt> 
<dd>#'</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/sec_2-4-8-2</p>
<dl> 
<dt>45.</dt> 
<dd>#P</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/sec_2-4-8-14</p>
<dl> 
<dt>46.</dt> 
<dd>bash</dd>
</dl>
<p>https://www.gnu.org/software/bash/</p>
<dl> 
<dt>47.</dt> 
<dd>John Foderaro</dd>
</dl>
<p>http://www.franz.com/~jkf/</p>
<dl> 
<dt>48.</dt> 
<dd><b>DEFVAR</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/mac_defparametercm_defvar.html</p>
<dl> 
<dt>49.</dt> 
<dd><b>DEFUN</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/mac_defun.html</p>
<dl> 
<dt>50.</dt> 
<dd><b>DEFMACRO</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/mac_defmacro.html</p>
<dl> 
<dt>51.</dt> 
<dd><b>COMPILE-FILE</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_compile-file.html</p>
<dl> 
<dt>52.</dt> 
<dd><b>C</b></dd>
</dl>
<p>http://c-faq.com/</p>
<dl> 
<dt>53.</dt> 
<dd><b>SHORT-SITE-NAME</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_short-sit_ng-site-name.html</p>
<dl> 
<dt>54.</dt> 
<dd><b>CMU CL</b></dd>
</dl>
<p>https://www.cons.org/cmucl/</p>
<dl> 
<dt>55.</dt> 
<dd><b>SBCL</b></dd>
</dl>
<p>http://www.sbcl.org/</p>
<dl> 
<dt>56.</dt> 
<dd>SourceForge bug tracker</dd>
</dl>
<p>https://sourceforge.net/p/clisp/bugs/</p>
<dl> 
<dt>57.</dt> 
<dd>SourceForge</dd>
</dl>
<p>https://sourceforge.net</p>
<dl> 
<dt>58.</dt> 
<dd>OpenID</dd>
</dl>
<p>http://openid.net/</p>
<dl> 
<dt>59.</dt> 
<dd>English</dd>
</dl>
<p>http://www.catb.org/esr/faqs/hacker-howto.html#skills4</p>
<dl> 
<dt>60.</dt> 
<dd><b>gdb</b></dd>
</dl>
<p>https://www.sourceware.org/gdb/</p>
<dl> 
<dt>61.</dt> 
<dd>Git</dd>
</dl>
<p>https://git-scm.com/</p>
<dl> 
<dt>62.</dt> 
<dd>libc</dd>
</dl>
<p>https://www.gnu.org/software/libc/</p>
<dl> 
<dt>63.</dt> 
<dd><i>Linux</i></dd>
</dl>
<p>https://www.kernel.org/</p>
<dl> 
<dt>64.</dt> 
<dd>VIM</dd>
</dl>
<p>https://www.vim.org</p>
