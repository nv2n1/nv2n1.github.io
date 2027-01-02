---
title: "shellia(3)"
name: "shellia"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shellia/"
description: "shellia – library for interactive shell scripts"
---

<p>shellia - library for interactive shell scripts</p> <h2>SYNOPSIS</h2>
<p>. /usr/share/shellia/ia[.interactive|.check|.debug|]</p><p>eval "$ia_init"</p><p>[[ia_nocheck [-f]] | [[ia_stdout|ia_ignore regex] ...]]</p><p>ia_add command-sequence</p><p>dbg [debug-level [debug-topic ...]] debug-output</p><p>ia [-c|-C] [-x]</p><h2>ENVIRONMENT</h2> <p>If <b>ia_logfile</b> contains the path to a writeable file, logfile output as seen by <b>ia</b> is appended to that file.</p><h2>DESCRIPTION</h2>
<p><b>shellia</b> is a library that allows one to run shell scripts silently or interactive and helps to check errors of commands that are combined in <b>steps</b>.</p>
<p>Each function of a shell program (including the main shell program) can include a group of <b>steps</b>. A group of <b>steps</b> should always be enclosed between an initializing line <b>eval &quot;$ia_init&quot;</b> and the line with command <b>ia</b> which starts the execution of the <b>steps</b>. Each <b>step</b> is a <i>command-sequence</i> given as string argument to <b>ia_add</b> The <i>command-sequence</i> contained in the string has the same requirements as if it would be given to the shell command <i>eval</i>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>. /usr/share/shellia/ia[.interactive|.check|.debug|]</b></b></dt> 
<dd>To only load the <b>shellia</b> interactive library for basic interactive features use <i>. /usr/share/shellia/ia.interactive</i>. To only load shellia check library to check stderr, stdout and exit-value of <b>steps</b> use <i>. /usr/share/shellia/ia.check</i>. TO only load the shellia debug library, to add <b>debug-output</b> to a shell script use <i>. /usr/share/shellia/ia.debug</i>. To source all shellia libraries listed above is the suggested method and can be done with <i>. /usr/share/shellia/ia</i>.</dd> 
<dt><b><b>ia_nocheck</b></b></dt> 
<dd>This command can be used, if the following <b>ia</b> command has enabled <b>check-mode</b> with option [<b>-c|-C</b>] for its group of <b>steps</b>. This will disable the check of <i>stderr</i> and <i>stdout</i> in the next single <b>ia_add</b> <b>step</b>. With option <b>-f</b> added, it will also disable checking the exit value of the next single step. Also if a <b>step</b> may exit the script, <b>ia_nocheck</b> can be used to prevent the message <i>ERROR: ia premature exit of ...</i>.</dd> 
<dt><b><b>ia_stdout</b> <i>regex</i></b></dt> 
<dd>to use this command, the following <b>ia</b> command has to be used with option <b>-c</b>. <i>regex</i> is a regular expressions as defined in <a href="/docs/linux/man/1-gawk/">gawk</a>(1), to define which output of the following <b>step</b> defined with <b>ia_add</b> will be standard output of the <b>step</b>. Each <b>step</b> can be preceded with any number of <b>ia_stdout</b> <i>regex</i> commands. Because the user can not suppress output allowed with <b>ia_stodut</b> with the option <b>-s</b>, <b>ia_stdout</b> should only be used, if the output is intended to be piped to another program. <i>regex</i> only needs to handle text without color-control-codes.</dd> 
<dt><b><b>ia_ignore</b> <i>regex</i></b></dt> 
<dd>to use this command, the following <b>ia</b> command has to be used with either option <b>-c</b> or <b>-C</b>. <i>regex</i> is a regular expressions as defined in <a href="/docs/linux/man/1-gawk/">gawk</a>(1), to define which output of the following <b>step</b> defined with <b>ia_add</b> will be ignored. Each <b>step</b> can be preceded with any number of <b>ia_ignore</b> <i>regex</i> commands. <i>regex</i> only needs to handle text without color-control-codes.</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>if this option is given to <b>ia</b> all <b>steps</b> previous added with <b>ia_add</b> will be checked with <b>check-mode</b> option <b>-c</b> (see <b>check-mode</b> below)</dd> 
<dt><b><b>-C</b></b></dt> 
<dd>if this option is given to <b>ia</b> all <b>steps</b> previous added with <b>ia_add</b> will be checked with <b>check-mode</b> option <b>-C</b>. (see <b>check-mode</b> below)</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>if this option is given to <b>ia</b> all <b>steps</b> previous added with <b>ia_add</b> will use <b>trace-mode</b>. (see <b>trace-mode</b> below)</dd>
</dl><h2>USAGE</h2>
<p>The examples listed below try to show the technical features of <b>shellia</b> in very small examples.</p>
<p>Be aware that the <b>step</b> size in the example listed below is only reasonable to demonstrate shellia features. Please read shellia(7) <b>NOTES</b>, to learn about a reasonable size of interactive <b>steps</b>.</p> <h3>Basic features</h3>
<p>A script using the basic features to print <i>hello world</i> may look like:</p> 
<pre>01  #!/bin/sh
02  . /usr/share/shellia/ia.interactive
03  eval &quot;$ia_init&quot;
04  ia_add &quot;echo \&quot;hello\&quot;&quot;
05  ia_add &quot;echo \&quot;world\&quot;&quot;
06  ia
</pre>
<p>In line 02 the <b>shellia</b> library <b>ia.interactive</b> is loaded. Line 03 initializes <b>shellia</b> and is needed before <b>shellia</b> functions can be used. It also consumes all shellia standard options, so that the remaining options will be <i>script-specific-options</i>. Line 04 and 05 are using <b>ia_add</b> to add the <i>echo</i> commands. The execution starts in line 06 with the <b>ia</b> command.</p>
<p>If the script is called without options, it only prints <i>hello</i> and <i>world</i>. If it is called with option <b>-i</b> it will run in interactive mode, as discussed in shellia(1) <b>Basic features</b>.</p>
<p>On <b>debian</b> systems this script may be found at <i>/usr/share/doc/shellia/examples/hello_world</i>.</p> <h3>Interactive-mode</h3>
<p>A script using a function in <b>interactive-mode</b> may look like:</p> 
<pre>01 . /usr/share/shellia/ia.interactive
02 say_hello()
03 {
04   local name
05   eval &quot;$ia_init&quot;
06   ia_add &quot;name=\&quot;$1\&quot;&quot;
07   ia_add &quot;echo \&quot;hello \$name\&quot;&quot;
08   ia
09 }
10 eval &quot;$ia_init&quot;
11 ia_add &quot;say_hello &lt;-i&gt; -- \&quot;$1\&quot;&quot;
12 ia
</pre>
<p>Line 01, 10, 12 are equivalent as in the previous example. Line 02, 03, 04, 07 and 09 are normal shell statements, with no additional comments. Line 05 to initialize <b>shellia</b> has to be done in each function. Line 06 sets variable name to $1. Line 08 starts the <b>steps</b> and is needed in all functions. Line 11 uses the special syntax <i>&lt;-i&gt;</i> which allows one to switch <b>-i</b> in <b>interactive-mode</b>.</p>
<p>On <b>debian</b> systems this script may be found at <i>/usr/share/doc/shellia/examples/hello_world_fun</i>.</p>
<p>See shellia(1) <b>Interactive-mode</b> to read about using this script.</p> <h3>check-mode</h3>
<p>Before demonstrating how to use the <b>check-mode</b> option <b>-c</b> or <b>-C</b> we first start with the following script, without any <b>check-mode</b> option:</p> 
<pre>01 . /usr/share/shellia/ia
02 say_hello()
03 {
04   echo &quot;hello $1&quot;
05   echo &quot;end of function say_hello&quot; &gt;&amp;2
06   return 5
07 }
08 eval &quot;$ia_init&quot;
09 ia_add &quot;say_hello \&quot;$1\&quot;&quot;
10 ia
</pre>
<p>If we run this script we get the following output and exit value:</p> 
<pre>01 $ ./hello_world_check &quot;shellia user&quot;
02 hello shellia user
03 end of function say_hello
04 $ echo $?
05 5
</pre>
<p>In the script lines 02 to 07 the function <i>say_hello</i> is defined. To call this function <b>shellia</b> specific syntax is used in script line 08 to 10. Let's assume the function <i>say_hello</i> may represent an external program, that we have to use, but are not allowed to change it. But we want to change the output presented to the user:</p> <ul> <li>the output &quot;end of function say_hello&quot; makes no sense for the user. We know it is harmless, and we just want to suppress it.</li> <li>output starting with &quot;hello&quot; is what we want. But any other output, that we may not have seen until now, should be displayed as error.</li> <li>We want to see every nonzero exit value as an error. Only an exit value of 5 seems to be ok and should not be displayed as error.</li>
</ul>
<p>We can get this with <b>check-mode</b> option <b>-c</b> or <b>-C</b>. There is a disccussion about which option to use in shellia(7) <b>When to use check option -c and -C</b>.</p> <h3>check-mode -c</h3>
<p>To get the wanted behaviour described in previous chapter with <b>check-mode</b> option <b>-c</b> we change script line 10 to:</p> 
<pre>10 ia -c
</pre>
<p>and get the following output:</p> 
<pre>01 $ ./hello_world_check &quot;shellia user&quot;
02 --- output with ERROR from &lt;hello_world_check&gt; running &lt;say_hello &quot;shellia user&quot;&gt; ---
03 e:hello
04 e:end of function say_hello
05 e:exit=5
06 --- (q)uit (r)edo (i)gnore (s)witch interactive ---
07 ?
</pre>
<p>Output line 01 shows where errors happended. The output lines 03 to 05 start with <i>e:</i> to classify the output as errors. Line 03 is also shown as error, because shellia does not know, that it is the wanted output. Line 04 is what we want to be suppressed. And line 05 now shows every nonzero exit as an error. To make the program to behave as wanted we can add the folloging lines +a, +b and +c before script line 09:</p> 
<pre>+a ia_stdout &quot;^hello &quot;
+b ia_ignore &quot;end of function say_hello$&quot;
+c ia_ignore &quot;^exit=5$&quot;
09 ia_add &quot;say_hello \&quot;$1\&quot;&quot;
</pre>
<p>Line +a will display the output we want to see, and line +b and +c will ignore and suppresses what we do not want to see.</p> <h3>check-mode -C</h3>
<p>A file that starts to fix <i>say_hello</i> with <b>check-mode</b> option <b>-C</b> is provided as example and the usage is explaind in shellia(1). On <b>debian</b> systems this script may be found at <i>/usr/share/doc/shellia/examples/hello_world_error</i>. The changed script line from the example in chapter <b>check-mode</b> is:</p> 
<pre>10 ia -C
</pre>
<p>and gives the following output:</p> 
<pre>01 $ ./hello_world_error &quot;shellia user&quot;
02 --- output with ERROR from &lt;hello_world_error&gt; running &lt;say_hello &quot;shellia user&quot;&gt; ---
03 e:end of function say_hello
04 e:exit=5
05 s:hello
--- (q)uit (r)edo (i)gnore (s)witch interactive ---
?
</pre>
<p>In line 05 <i>s:</i> already classifies the output as <i>stdout</i>. To make the program behave as wanted we can add the folloging lines +a and +b before script line 09:</p> 
<pre>+a ia_ignore &quot;end of function say_hello$&quot;
+b ia_ignore &quot;^exit=5$&quot;
09 ia_add &quot;say_hello \&quot;$1\&quot;&quot;
</pre>
<h3>debug-mode</h3>
<p>The library <i>ia.debug</i> includes functions to add <b>debug-output</b> to a shell script. The <i>script.using.shellia</i> can then be called with a <i>debug-runtime-config</i> to define the <b>debug-level</b> and to select <b>debug-topics</b>. See shellia(1) <b>debug-mode</b> to learn about <i>debug-runtime-config</i>.</p>
<p>A simple script to add <b>debug-output</b> without <b>debug-level</b> or <b>debug-topics</b> is:</p> 
<pre>01 . /usr/share/shellia/ia
02 say_hello_world()
03 {
04   dbg &quot;say_hello function start&quot;
05   echo &quot;hello world&quot;
06   dbg &quot;say_hello function end&quot;
07 }
08 eval &quot;$ia_init&quot;
09 ia_add &quot;dbg \&quot;main program\&quot;&quot;
10 ia_add say_hello_world
11 ia
</pre>
<p>Line 01, 08, 10 and 11 are already explained in a previous example. Line 04, 06 and 09 adds <b>debug-output</b>. Because no <b>debug-level</b> is defined the lowest possible value <i>1</i> is used.</p>
<p>In this script <b>debug-output</b> can be turned on when the script is started with a runtime <b>debug-level</b> greater or equal to <i>1</i>.</p>
<p>If you want to use <b>debug-level</b> <i>3</i> in the function, you can change the following lines:</p> 
<pre>04   dbg 3 &quot;say_hello function start&quot;
06   dbg 3 &quot;say_hello function end&quot;
</pre>
<p>Now a <b>debug-runtime-level</b> of at least 3 is needed to produce output for the changed lines.</p>
<p>Sometimes it is not enough to have <b>debug-levels</b> and you need <b>debug-topics</b> to define which <b>debug-output</b> has to be shown. You can give a free defined <b>debug-topic</b> to each <i>debug-statement</i> line. Normally you should only use a limited number of <b>debug-topics</b> to make things not to complicated.</p>
<p>We change 2 lines to the free invented <b>debug-topics</b> called <i>start</i> and <i>end</i>:</p> 
<pre>04   dbg 3 start &quot;say_hello function start&quot;
06   dbg 3 end &quot;say_hello function end&quot;
</pre>
<p>The script now should look like the <i>hello_world_debug</i> script, that on <b>debian</b> systems may be found at <i>/usr/share/doc/shellia/examples/hello_world_debug</i>.</p>
<p>See shellia(1) <b>debug-mode</b> to read about using this script.</p> <h3>log-mode</h3>
<p>The library <i>ia.log</i> includes functions to add logging to a shell script.</p>
<p>In the logfile each line starts with a number of bars. Following lines with the same number of bars, result from the same function, which is used as header.</p>
<p>A simple script with logging called <i>hello_world_log</i> is provided as example. On <b>debian</b> systems it may be found at <i>/usr/share/doc/shellia/examples/hello_world_log</i>. A part of this script is:</p> 
<pre>01 ia_logfile=&quot;$(mktemp)&quot;
02 export ia_logfile
03 . /usr/share/shellia/ia
04 say_hello()
05 {
06   local name
07   eval &quot;$ia_init&quot;
08   ia_add &quot;dbg \&quot;function say_hello called with $# arguments\&quot;&quot;
09   ia_add &quot;name=\&quot;$1\&quot;&quot;
10   ia_stdout &quot;^hello&quot;
11   ia_add &quot;echo \&quot;hello \$name\&quot;&quot;
12   ia -c
13 }
14 eval &quot;$ia_init&quot;
15 ia_add &quot;dbg \&quot;main program begin\&quot;&quot;
16 ia_nocheck # do not check the already checked output of next line
17 ia_add &quot;say_hello &lt;-i&gt; -- \&quot;$1\&quot;&quot;
18 ia -c
</pre>
<p>In line 03 the <b>ia</b> library is loaded, which also loads <b>ia.log</b>. The logging is simply enabled by setting variable <b>ia_logfile</b> in line 01 with the path to the logfile and exporting it in line 02. The new logfile output will be appended to the logfile.</p>
<p>To see 2 levels of logging in the logfile we have a main program and a function in the example. Both use <b>check-mode</b> with <i>ia -c</i> in line 07 and 14 which allows one to log checked output. To not double check the function <i>say_hello</i> in the main program line 16 <i>ia_nocheck</i> is added to not check the output of line 17.</p>
<p>The output to the logfile is discussed in shellia(1).</p> <h3>trace-mode</h3>
<p><b>Trace-mode</b> can be enabled with <i>ia -x</i> for a group of <b>steps</b>. When tracemode is enabled, before each <b>step</b> <i>set -x</i> is called and after each stet <i>set +x</i> is called. This way, no <b>shellia</b> internal commands are traced.</p>
<p>A simple script with <b>trace-mode</b> called <i>hello_world_trace</i> is provided as example. On <b>debian</b> systems it may be found at <i>/usr/share/doc/shellia/examples/hello_world_trace</i>. A part of this script is:</p> 
<pre>01 . /usr/share/shellia/ia
02 write_file() {
03   eval &quot;$ia_init&quot;
04   ia_add &quot;echo \&quot;hello $2\&quot; &gt;$1&quot;
05   ia -c -x
06 }
07 show_file() {
08   eval &quot;$ia_init&quot;
09   ia_stdout &quot;^hello&quot;
10   ia_add &quot;cat $1&quot;
11   ia -c -x
12 }
13 eval &quot;$ia_init&quot;
14 ia_add &quot;file=\&quot;\$(mktemp)\&quot;&quot;
15 ia_add &quot;write_file &lt;-i&gt; -- \&quot;\$file\&quot; \&quot;$1\&quot;&quot;
16 ia_stdout &quot;.&quot;
17 ia_add &quot;show_file &lt;-i&gt; -- \&quot;\$file\&quot;&quot;
18 ia_add &quot;rm -f \&quot;\$file\&quot;&quot;
19 ia -c -x
</pre>
<p>Without <b>trace-mode</b> (without <b>-x</b> in line 05 11 and 19) this script would just print one line starting with <i>hello</i>. The following output is printed when calling</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world_trace &quot;shellia user&quot;
+ mktemp
+ file=/tmp/tmp.zCDaHg9dFP
+ echo hello shellia user
+ write_file -- /tmp/tmp.zCDaHg9dFP shellia user
+ cat /tmp/tmp.zCDaHg9dFP
+ show_file -- /tmp/tmp.zCDaHg9dFP
hello shellia user
+ rm -f /tmp/tmp.zCDaHg9dFP
</pre>
<p>Because <b>log-mode</b> is enabled the following log is written:</p> 
<pre>|hello_world_trace
|+ mktemp
|+ file=/tmp/tmp.zCDaHg9dFP
||hello_world_trace/write_file
||+ echo hello shellia user
|+ write_file -- /tmp/tmp.zCDaHg9dFP shellia user
||hello_world_trace/show_file
||+ cat /tmp/tmp.zCDaHg9dFP
||s:hello shellia user
|+ show_file -- /tmp/tmp.zCDaHg9dFP
|s:hello shellia user
|+ rm -f /tmp/tmp.zCDaHg9dFP
</pre>
<p>The log shows, that <b>trace-mode</b> output is included in the <b>log-mode</b> output hierarchy. To get <b>trace-mode</b> output in a logfile, it is important that <b>log-mode</b> and also <b>check-mode</b> is enabled.</p>
<p>Also if <b>no-check</b> is used for a <b>step</b>, this step will not create <b>trace-mode</b> output in the logfile.</p> <h3>variable in Interactive-mode</h3>
<p>If you want to enable the user to see the value of a variable, before it is used, with key press <b>v</b>, you can write <i>$&lt;var&gt;</i> instead of <i>\$var</i> or <i>\${var}</i>.</p> <h2>high level functions</h2> <h3>ia_ssh</h3> <p><b>ia_add</b> &quot;<b>ia_ssh</b> <i>ssh-options</i> [<b>--fd</b> <i>fd</i>] [<b>--vars</b> <i>vars</i>] <i>destination</i> <i>shellia-script</i>&quot;</p><p>Options:</p> 
<pre>&lt;ssh-options&gt;     ssh options described in ssh(1)
&lt;fd&gt;              the filedescriptors &lt;fd&gt; will be transferred
&lt;vars&gt;            the variables &lt;vars&gt; will be provided
&lt;destination&gt;     ssh destination described in ssh(1)
&lt;shellia-script&gt;  script that can use the transferred filedescriptors
                  and variables
</pre>
<p><b>ia_ssh</b> transfers additional to the filedescriptors <b>stderr</b> and <b>stdout</b> the shellia filescriptors <b>$ia_direct_stderr_fd</b> and <b>$ia_log_fd</b> with <b>ssh</b>. Also the variables listed in <b>$ia_inherit_vars</b> are provided to the remote <i>shellia-script</i>.</p>
<p>With <b>$ia_log_fd</b> the remote <i>shellia-script</i> does not need to use an own logfile and the log can be written to the local logfile.</p>
<p>Warning: The order of data transferred by filedescriptors may change within a single shellia step.</p> <h2>PREFIX</h2>
<p>Commands or global variables brought by <b>shellia</b> normally start with <b>ia</b> (see <b>NAME</b> in shellia(7)). If <b>ia.debug</b> is used there will also be commands and global variables that start with <i>dbg</i>. But if you already use one or both of this prefixes, you can change them, while loading the library.</p>
<p>The example changes <b>ia</b> to <i>mycmd</i> and <i>dbg</i> to <i>myprnt</i>:</p> 
<pre>ia_prefix=mycmd
dbg_prefix=myprnt
. /usr/share/shellia/ia
</pre>
<p>Now the new prefixes have to be used, e.g. <i>ia_add</i> is now <i>mycmd_add</i>.</p> <h2>WARNING</h2>
<p>It is not always possible to separate <b>sellia</b>'s internal variables from script variables. For this reason variable names starting with <b>ia_</b> should not be used in scripts.</p> <h2>SEE ALSO</h2>
<p>shellia(1), shellia(7), <a href="/docs/linux/man/1-gawk/">gawk</a>(1)</p> <h2>Author</h2>
<p>bernd.schumacher@hpe.com</p>
<p>License: GNU General Public License, version 3</p> <h2>Copyright</h2>
<p>Bernd Schumacher &lt;bernd.schumacher@hpe.com&gt; (2007-2020)</p>
