---

title: "gosh(1)"
name: "gosh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gosh/"
description: "gosh – a Scheme script interpreter"
---

<p>gosh – a Scheme script interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>gosh [-bhiqV] [-I path ] [-A path ] [-u module ] [-l file ] [-L file ] [-e expr ] [-E expr ] [-m module ] [-f flag ] [-F feature ] [-p type ] [-r standard ] [--] [ script argument ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Gosh</i> is a stand-alone Scheme interpreter built on top of the <i>Gauche</i> Scheme script engine.</p>
<p>When <i>script</i> is given, gosh loads the script, evaluating Scheme code in it. Then, if the <i>script</i> defines a procedure named <i>main,</i> gosh calls it with a single argument which is a list of the script name and subsequent arguments. When <i>main</i> returns an integer value, gosh exits with it as an exit code. If <i>main</i> returns non-integer value, or an error is signaled during evaluation, gosh exits with exit code 70 (EX_SOFTWARE). See SRFI-22 (http://srfi.schemers.org/srfi-22/srfi-22.html) for details. If there's no <i>main</i> procedure defined in the script, gosh exits with code 0 after loading the script file.</p>
<p>If no script file is given, gosh goes into an interactive mode. By default, gosh prompts the user to enter a Scheme expression, read and evaluates it, then prints the result, until EOF is read. If the standard input is not a terminal, however, gosh doesn't print a prompt; it allows a user to use gosh as a filter program. This behavior can be controlled by -i or -b option; see below.</p>
 <h2>OPTIONS</h2>
<p>Command line options are processed before loading the script file or entering the interactive mode.</p>
<p>The options -I, -A, -u, -l, -L, -e and -E are processed in the order of appearance. For example, adding a load path by -I option affects the -l options after it, but not the ones before it.</p>

<dl> 
<dt><b>-V</b></dt> 
<dd>Prints gosh version and exits.</dd> 
<dt><b>-b</b></dt> 
<dd>Batch mode. Doesn't print prompt even the standard input is a terminal. Supersedes -i.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message to stdout and exit with 0.</dd> 
<dt><b>-i</b></dt> 
<dd>Interactive mode. Forces to print prompt, even the standard input is not a terminal.</dd> 
<dt><b>-q</b></dt> 
<dd>Prevents reading the default initialization file.</dd> 
<dt><b>-I</b><i>path</i></dt> 
<dd>Adds <i>path</i> in front of the load path list.</dd> 
<dt><b>-A</b><i>path</i></dt> 
<dd>Appends <i>path</i> to the tail of the load path list.</dd> 
<dt><b>-u</b><i>module</i></dt> 
<dd>Loads and imports <i>module,</i> as if &quot;(use <i>module</i> )&quot; is specified in the code.</dd> 
<dt><b>-l</b><i>file</i></dt> 
<dd>Loads a Scheme file <i>file.</i></dd> 
<dt><b>-L</b><i>file</i></dt> 
<dd>Like -l, but doesn't complain if <i>file</i> doesn't exist.</dd> 
<dt><b>-e</b><i>expr</i></dt> 
<dd>Evaluates a Scheme expression <i>expr.</i></dd> 
<dt><b>-E</b><i>expr</i></dt> 
<dd>Same as -e, except that the <i>expr</i> is read as if it is surrounded by parenthesis.</dd> 
<dt><b>-m</b><i>module</i></dt> 
<dd>When the script file is given, this option specifies the name of the module in which the &quot;main&quot; procedure is defined. The default is &quot;user&quot;.</dd> 
<dt><b>-p</b><i>type</i></dt> 
<dd>Turns on the profiler. <i>Type</i> can be either 'time' or 'load'.</dd> 
<dt><b>-r</b><i>standard</i></dt> 
<dd>Starts gosh with the default environment defined in RnRS, where n is determined by <i>standard.</i> Currently, only 7 is the valid value of <i>standard.</i></dd> 
<dt><b>-v</b><i>version</i></dt> 
<dd>If <i>version</i> is not the running Gauche's version, but the specified verision is installed in the system, execute that version's gosh instead. This is useful when you want to invoke a specific version of Gauche. The version must be 0.9.6 or later.</dd> 
<dt><b>-f</b><i>flag</i></dt> 
<dd>Sets various flags. <br/> case-fold use case-insensitive reader (as in R5RS) <br/> load-verbose report while loading files <br/> include-verbose report while including files <br/> no-inline don't inline primitive procedures and constants <br/> (combined no-inline-globals, no-inline-locals, <br/> no-inline-constants and no-inline-setters.) <br/> no-inline-globals don't inline global procedures. <br/> no-inline-locals don't inline local procedures. <br/> no-inline-constants don't inline constants. <br/> no-inline-setters don't inline setters. <br/> no-post-inline-pass don't run post-inline optimization pass. <br/> no-lambda-lifting-pass don't run lambda lifting optimization pass. <br/> no-post-inline-pass don't run post-inline optimization pass. <br/> no-source-info don't retain source information. <br/> read-edit enable input editing mode, if terminal supports it. <br/> no-read-edit disable input editing mode. <br/> safe-string-cursors performs extra validation for use of string cursors. <br/> warn-legacy-syntax print warning when legacy Gauche syntax <br/> is encountered. <br/> test assume being run in the build tree; tries to <br/> load files from the current build instead of <br/> installation directories. Useful to test <br/> the build without installation.</dd> 
<dt><b>-F</b><i>feature</i></dt> 
<dd>Makes <i>feature</i> available in cond-expand forms.</dd> 
<dt><b>--</b></dt> 
<dd>Specifies that there are no more options. If there are more arguments after this, they are taken as script file name and its arguments.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GAUCHE_LOAD_PATH</b></dt> 
 
<dt>A colon separated list of the load paths.</dt> 
<dd>The paths are appended before the system default load paths.</dd> 
<dt><b>GAUCHE_DYNLOAD_PATH</b></dt> 
 
<dt>A colon separated list of the load paths for dynamically loaded</dt> 
<dd>objects. The paths are appended before the system default load paths.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Shiro Kawai (shiro @ acm . org)</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gauche-config/">gauche-config</a>(1)</p>
<p>Gauche Scheme script engine: <br/> https://practical-scheme.net/gauche/</p>
<p>For the information about Scheme language, see <br/> https://www.schemers.org/</p>
