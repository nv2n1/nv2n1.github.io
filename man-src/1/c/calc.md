---

title: "calc(1)"
name: "calc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calc/"
description: "calc – arbitrary precision calculator"
---

<p>calc – arbitrary precision calculator</p> <h2>SYNOPSIS</h2>
<p>calc [-c] [-C] [-d] [-D calc_debug[:resource_debug[:user_debug]]] [-e] [-f filename] [-h] [-i] [-m mode] [-O] [-p] [-q] [-s] [-u] [-v] [[--] calc_cmd ...]</p><p>#!/usr/bin/calc [optional_other_flags ...] -f</p><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Continue reading command lines even after a scan/parse error has caused the abandonment of a line. Note that this option only deals with scanning and parsing of the calc language. It does not deal with execution or run-time errors. <p>For example:</p>  <pre>calc read many_errors.cal</pre> <p>will cause <b>calc</b> to abort on the first syntax error, whereas:</p>  <pre>calc -c read many_errors.cal</pre> <p>will cause <b>calc</b> to try to process each line being read despite the scan/parse errors that it encounters.</p> <p>By default, calc startup resource files are silently ignored if not found. This flag will report missing startup resource files unless <b>-d</b> is also given.</p>  </dd> 
<dt><b>-C</b></dt> 
<dd>Permit the execution of custom builtin functions. Without this flag, calling the custom() builtin function will simply generate an error. <p>Use of this flag may cause <b>calc</b> to execute functions that are non-standard and that are not portable. Custom builtin functions are disabled by default for this reason.</p>  </dd> 
<dt><b>-d</b></dt> 
<dd>Disable the printing of the opening title. The printing of resource file debug and informational messages is also disabled as if <b>config(&quot;resource_debug&quot;, 0)</b> had been executed. <p>For example:</p> <p> <br/> calc &quot;read qtime; qtime(2)&quot;</p> <p>will output something like:</p>  <pre>qtime(utc_hr_offset) defined
It's nearly ten past six.</pre> <p>whereas:</p>  <pre>calc -d &quot;read qtime; qtime(2)&quot;</pre> <p>will just print:</p>  <pre>It's nearly ten past six.</pre> <p>This flag disables the reporting of missing calc startup resource files.</p>  <p>This flag also disables the printing the leading tilde. For example:</p>  <pre>calc 2/3</pre> <p>will print:</p>  <pre>~0.66666666666666666667</pre>  <p>whereas:</p>  <pre>calc -d 2/3</pre> <p>will just print:</p>  <pre>0.66666666666666666667</pre>   </dd> 
<dt><b>-D</b> calc_debug[:resource_debug[:user_debug]]</dt> 
<dd>Force the initial value of config(&quot;calc_debug&quot;), config(&quot;resource_debug&quot;) and config(&quot;user_debug&quot;). <p>The : separated strings are interpreted as signed 32 bit integers. After an optional leading sign a leading zero indicates octal conversion, and a leading ``0x'' or ``0X'' hexadecimal conversion. Otherwise, decimal conversion is assumed.</p> <p>By default, <i>calc_debug</i> is 0, <i>resource_debug</i> is 3 and <i>user_debug</i> is 0.</p> <p>For more information use the following <b>calc</b> command:</p>  <pre>help config</pre>  </dd> 
<dt><b>-e</b></dt> 
<dd>Ignore any environment variables on startup. The getenv() builtin will still return values, however.  </dd> 
<dt><b>-f</b> filename</dt> 
<dd>This flag is normally only with calc shell scripts. <p>This flag is required when using calc in <b>shell script mode</b>. It must be at the end of the initial <b>#!</b> line of the script, as in:</p>  <pre><i>#!/usr/bin/calc</i> [optional_other_flags ...] <b>-f</b></pre> <p>the rest of the file will be processed in <b>shell script mode</b>.</p>  <p>A common flag to use, prior to the <b>-f</b> on the #! line is the <b>-q</b> flag. For example:</p>  <pre><i>#!/usr/bin/calc</i> <b>-q</b> <b>-f</b></pre>  <p>See <b>SHELL SCRIPT MODE</b> section of this man page below for details.</p> <p>While the actual form of this flag is:</p> <p> <br/> <b>-f</b> filename</p> <p>for systems that treat an executable that begins with <b>#!</b> as a script, the path of the executable is appended by the kernel as the final argument to the exec() system call. This is why the <b>-f</b> flag at the very end of the <b>#!</b> line.</p> <p>It is possible use <b>-f</b> filename on the command line:</p>  <pre><i>calc</i> [optional_other_flags ...] <b>-f</b> filename</pre> <p>This will cause calc to process lines in <b>filename</b> in <b>shell script mode</b>.</p>  <p><b>NOTE:</b> The use of <b>-f</b> does <b>NOT</b> imply <b>-q</b> and thus one would need to use</p>  <pre><i>calc</i> [optional_other_flags ...] <b>-q</b> <b>-f</b> filename</pre> <p>to disable the use of calc startup files as well.</p>  <p>The use of <b>-f</b> filename implies the <b>-s</b> flag.</p>  </dd> 
<dt><b>-h</b></dt> 
<dd>Print a help message. This option implies <b>-q</b>. This is equivalent to the <b>calc</b> command help help. The help facility is disabled unless the mode is 5 or 7. See <b>-m</b>.  </dd> 
<dt><b>-i</b></dt> 
<dd>Become interactive if possible. This flag will cause <b>calc</b> to drop into interactive mode after the <i>calc_cmd</i> arguments on the command line are evaluated. Without this flag, <b>calc</b> will exit after they are evaluated. <p>For example:</p>  <pre>calc 2+5</pre> <p>will print the value 7 and exit whereas:</p>  <pre>calc -i 2+5</pre> <p>will print the value 7 and prompt the user for more <b>calc</b> commands.</p>  </dd> 
<dt><b>-m</b> mode</dt> 
<dd>This flag sets the permission mode of <b>calc</b>. It controls the ability for <b>calc</b> to open files and execute programs. <i>Mode</i> may be a number from 0 to 7. <p>The mode value is interpreted in a way similar to that of the <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) octal mode:</p>  <pre>0  do not open any file, do not execute progs
1  do not open any file
2  do not open files for reading, do not execute progs
3  do not open files for reading
4  do not open files for writing, do not execute progs
5  do not open files for writing
6  do not execute any program
7  allow everything (default mode)</pre> <p>If one wished to run <b>calc</b> from a privileged user, one might want to use <b>-m</b> 0 in an effort to make <b>calc</b> somewhat more secure.</p> <p>Mode bits for reading and writing apply only on an open. Files already open are not effected. Thus if one wanted to use the <b>-m</b> 0 in an effort to make <b>calc</b> somewhat more secure, but still wanted to read and write a specific file, one might want to do in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/1-ksh/">ksh</a></b>(1), <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1)-like shells:</p>  <pre>calc -m 0 3&lt;a.file</pre> <p>Files presented to <b>calc</b> in this way are opened in an unknown mode. <b>Calc</b> will attempt to read or write them if directed.</p> <p>If the mode disables opening of files for reading, then the startup resource files are disabled as if <b>-q</b> was given. The reading of key bindings is also disabled when the mode disables opening of files for reading.</p>  </dd> 
<dt><b>-O</b></dt> 
<dd>Use the old classic defaults instead of the default configuration. This flag as the same effect as executing <b>config(&quot;all&quot;, &quot;oldcfg&quot;)</b> at startup time. <p>NOTE: Older versions of calc used <b>-n</b> to setup a modified form of the default calc configuration. The <b>-n</b> flag currently does nothing. Use of the <b>-n</b> flag is now deprecated and may be used for something else in the future.</p>  </dd> 
<dt><b>-p</b></dt> 
<dd>Pipe processing is enabled by use of <b>-p</b>. For example:  <pre>calc -p &quot;2^21701-1&quot; | fizzbin</pre> <p>In pipe mode, <b>calc</b> does not prompt, does not print leading tabs and does not print the initial header. The <b>-p</b> flag overrides <b>-i</b>.</p>  <p>When running calc as a shell script (see <b>SHELL SCRIPT MODE</b> for details), calc will close standard input (stdin) during startup <b>UNLESS</b> the <b>-p</b> flag is given on the command line. When calc is running in <b>shell script mode</b>, shell scripts that call the <b>prompt</b>(str) builtin will not work properly (the prompt builtin will always fail) unless the <b>-p</b> flag is given on the command line.</p>  </dd> 
<dt><b>-q</b></dt> 
<dd>Disable the reading of the startup scripts. <p>This allows the script to run independently of startup scripts such those managed by the <b>$CALCRC</b> environment variable. For example, this will disable the use of the common calcrc file (usually ~/.calcrc).</p>  </dd> 
<dt><b>-s</b></dt> 
<dd>By default, all <i>calc_cmd</i> args are evaluated and executed. This flag will disable their evaluation and instead make them available as strings for the argv() builtin function.  </dd> 
<dt><b>-u</b></dt> 
<dd>Disable buffering of stdin and stdout.  </dd> 
<dt><b>-v</b></dt> 
<dd>Print the <b>calc</b> version number and exit.  </dd> 
<dt><b>--</b></dt> 
<dd>The double dash indicates to calc that no more options follow. Thus calc will ignore a later argument on the command line even if it starts with a dash. This is useful when entering negative values on the command line as in:  <pre>calc -p -- -1 - -7</pre>   </dd>
</dl> <h2>CALC COMMAND LINE</h2>
<p>With no <i>calc_cmd</i> arguments, <b>calc</b> operates interactively. If one or more arguments are given on the command line and <b>-s</b> is NOT given, then <b>calc</b> will read and execute them and either attempt to go interactive according as the <b>-i</b> flag was present or absent.</p>
<p>If <b>-s</b> is given, <b>calc</b> will not evaluate any <i>calc_cmd</i> arguments but instead make them available as strings to the argv() builtin function.</p>
<p>Sufficiently simple commands with no characters like parentheses, brackets, semicolons, '*', which have special interpretations in UNIX shells may be entered, possibly with spaces, until the terminating newline. For example:</p>

<pre>calc 23 + 47</pre><p>will print 70. However, command lines will have problems:</p>

<pre>calc 23 * 47

calc -23 + 47</pre><p>The first example above fails because the shell interprets the '*' as a file glob. The second example fails because '-23' is viewed as a calc option (which it is not) and do calc objects to that it thinks of as an unknown option. These cases can usually be made to work as expected by enclosing the command between quotes:</p>

<pre>calc '23 * 47'

calc &quot;print sqrt(2), exp(1)&quot;</pre><p>or in parentheses and quotes to avoid leading -'s as in:</p>

<pre>calc '(-23 + 47)'</pre><p>One may also use a double dash to denote that calc options have ended as in:</p>

<pre>calc -- -23 + 47

calc -q -- -23 + 47</pre><p>If '!' is to be used to indicate the factorial function, for shells like <b>csh</b><i>(1)</i> for which '!' followed by a non-space character is used for history substitution, it may be necessary to include a space or use a backslash to escape the special meaning of '!'. For example, the command:</p>

<pre>print 27!^2</pre><p>may have to be replaced by:</p>

<pre>print 27! ^2    or      print 27\!^2</pre><p>Reading from standard input when calc is part of a pipe works as long as the -p flag is given to calc. For example, this will print chongo was here:</p>

<pre>echo chongo was here | calc -p 'print fgetline(files(0));'

</pre><p>while this does not:</p>

<pre>echo chongo was here | calc 'print fgetline(files(0));'

</pre><p>nor will this print chongo was here:</p>

<pre>echo chongo was here | calc -i 'print fgetline(files(0));'

</pre><p>This is because without <b>-p</b>, the interactive parser, in an effort to parse interactive commands, flushes data on standard input.</p>
 <h2>CALC STARTUP FILES</h2>
<p>Normally on startup, if the environment variable <b>$CALCRC</b> is undefined and <b>calc</b> is invoked without the <b>-q</b> flag, or if <b>$CALCRC</b> is defined and calc is invoked with <b>-e</b>, <b>calc</b> looks for a file &quot;startup&quot; in the calc resource directory <b>.calcrc</b> in the user's home directory, and <b>.calcinit in the current directory.</b> If one or more of these are found, they are read in succession as <b>calc</b> scripts and their commands executed. When defined, <b>$CALCRC</b> is to contain a ':' separated list of names of files, and if calc is then invoked without either the <b>-q</b> or <b>-e</b> flags, these files are read in succession and their commands executed. No error condition is produced if a listed file is not found.</p>
<p>If the mode specified by <b>-m</b> disables opening of files for reading, then the reading of startup files is also disabled as if <b>-q</b> was given.</p>
 <h2>CALC FILE SEARCH PATH</h2>
<p>If the environment variable <b>$CALCPATH</b> is undefined, or if it is defined and <b>calc</b> is invoked with the <b>-e</b> flag, when a file name not beginning with <b>/</b>, <b>~</b> or <b>./</b>, is specified as in:</p>

<pre>calc read myfile</pre><p><b>calc</b> searches in succession:</p>

<pre>./myfile
./myfile.cal
/usr/lib/myfile
/usr/lib/myfile.cal
/usr/share/calc/custom/myfile
/usr/share/calc/custom/myfile.cal</pre><p>If the file is found, the search stops and the commands in the file are executed. It is an error if no readable file with the specified name is found. An alternative search path can be specified by defining <b>$CALCPATH</b> in the same way as PATH is defined, as a ':' separated list of directories, and then invoking <b>calc</b> without the <b>-e</b> flag.</p>
<p><b>Calc</b> treats all open files, other than stdin, stdout and stderr as files available for reading and writing. One may present <b>calc</b> with an already open file using <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/1-ksh/">ksh</a></b>(1), <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1)-like shells is to:</p>
<p> <br/> calc 3&lt;open_file 4&lt;open_file2 <br/>
</p>
<p>For more information use the following <b>calc</b> commands:</p>

<pre>help help
help overview
help usage
help environment
help config</pre>
 <h2>SHELL SCRIPT MODE</h2>
<p>If the first line of an executable file begins <b>#!</b> followed by the absolute pathname of the <b>calc</b> program and the first line ends with the flag <b>-f</b> as in:</p>

<pre><i>#!/usr/bin/calc</i> [optional_other_flags ...] <b>-f</b></pre><p>the rest of the file will be processed in <b>shell script mode</b>. Note that <b>-s</b> <b>-f</b> must be at the end of the initial ``#!'' line. Any other optional <b>optional_other_flags</b> must come before the <b>-f</b> flag.</p>
<p>In <b>shell script mode</b> the contents of the file are read and executed as if they were in a file being processed by a read command, except that a &quot;command&quot; beginning with '#' followed by whitespace and ending at the next newline is treated as a comment. Any optional <b>optional_other_flags</b> will be parsed first followed by the later lines within the script itself.</p>
<p>In <b>shell script mode</b>, <b>-s</b> is always assumed. In addition, <b>-d</b> and <b>-p</b> are automatically set if <b>-i</b> is not given.</p>
<p><b>NOTE:</b> The use of <b>-f</b> does <b>NOT</b> imply <b>-q</b> and thus one would need to use</p>

<pre><i>calc</i> [optional_other_flags ...] <b>-q</b> <b>-f</b> filename</pre><p>to disable the use of calc startup files as well.</p>
<p>For example, if the file <b>/tmp/mersenne</b>:</p>

<pre><i>#!/usr/bin/calc</i> <b>-q</b> <b>-f</b>
/* setup */
argc = argv();
program = argv(0);
stderr = files(2);
/* parse args */
if (argc != 2) {
    fprintf(stderr, &quot;usage: %s exp0, program);
    abort &quot;must give one exponent arg&quot;;
}
exp = eval(argv(1));
if (!isint(exp) || exp &lt; 0) {
    fprintf(stderr, &quot;%s: exp must be non-negative integer0, program);
    abort &quot;must give one exponent arg&quot;;
}
/* print the mersenne number */
print &quot;2^&quot;: exp : &quot;-1 =&quot;, 2^exp-1;</pre><p>is made an executable file by:</p>

<pre>chmod +x /tmp/mersenne</pre><p>then the command line:</p>

<pre>/tmp/mersenne 127</pre><p>will print:</p>

<pre>2^127-1 = 170141183460469231731687303715884105727</pre><p>Note that because <b>-s</b> is required in <b>shell script mode</b> non-dashed args are made available as strings via the <b>argv</b>() builtin function. Therefore:</p>

<pre>2^eval(argv(1))-1</pre><p>will print the decimal value of 2^n-1 whereas</p>

<pre>2^argv(1)-1</pre><p>will not.</p>

<p>By default, using calc startup in <b>shell script mode</b>, calc will close standard input (stdin). Thus builtin functions such as <b>prompt</b>(str) will fail (return a null value). Calc shell scripts that call the <b>prompt</b>(str) builtin will not work properly (the prompt builtin will always fail and return a null value) unless the <b>-p</b> flag is given on the command line.</p>

<p>The following shell script will always print &quot;got null&quot; because stdin will be closed by calc during startup:</p>

<pre>#!/usr/bin/calc -q -f
# The prompt will ALWAYS FAIL and return a null value
n = prompt(&quot;Test&gt; &quot;);
if (isnull(n)) {
  print(&quot;got null&quot;);
} else {
  print(&quot;got &quot; + n);
}</pre><p>However the following shell script (note the <b>-p</b> before the <b>-f</b> in the 1st line) will be interactive, prompt with &quot;Test&gt; &quot; and print the &quot;got&quot; result as expected:</p>

<pre>#!/usr/bin/calc -q -p -f
n = prompt(&quot;Test&gt; &quot;);
if (isnull(n)) {
  print(&quot;got null&quot;);
} else {
  print(&quot;got &quot; + n);
}</pre>
<p>Note in the example above, the <b>-p</b> flag must be given before the final <b>-f</b> command line flag.</p>
 <h2>DATA TYPES</h2>
<p>Fundamental builtin data types include integers, real numbers, rational numbers, complex numbers and strings.</p>
<p>By use of an object, one may define an arbitrarily complex data types. One may define how such objects behave a wide range of operations such as addition, subtraction, multiplication, division, negation, squaring, modulus, rounding, exponentiation, equality, comparison, printing and so on.</p>
<p>For more information use the following <b>calc</b> commands:</p>
<p> <br/> help types <br/> help obj <br/> show objfuncs <br/>
</p>
 <h2>VARIABLES</h2>
<p>Variables in <i>calc</i> are typeless. In other words, the fundamental type of a variable is determined by its content. Before a variable is assigned a value it has the value of zero.</p>
<p>The scope of a variable may be global, local to a file, or local to a procedure. Values may be grouped together in a matrix, or into a list that permits stack and queue style operations.</p>
<p>For more information use the following <b>calc</b> commands:</p>
<p> <br/> help variable <br/> help mat <br/> help list <br/> show globals <br/>
</p>
 <h2>INPUT/OUTPUT</h2>
<p>A leading ``0x'' implies a hexadecimal value, a leading ``0b'' implies a binary value, and a ``0'' followed by a digit implies an octal value. Complex numbers are indicated by a trailing ``i'' such as in ``3+4i''. Strings may be delimited by either a pair of single or double quotes. By default, <i>calc</i> prints values as if they were floating point numbers. One may change the default to print values in a number of modes including fractions, integers and exponentials.</p>
<p>A number of stdio-like file I/O operations are provided. One may open, read, write, seek and close files. Filenames are subject to `` '' expansion to home directories in a way similar to that of the Korn or C-Shell.</p>
<p>For example:</p>
<p> <br/> ~/.calcrc <br/> ~chongo/lib/fft_multiply.cal <br/>
</p>
<p>For more information use the following <b>calc</b> command:</p>
<p> <br/> help file <br/>
</p>
 <h2>CALC LANGUAGE</h2>
<p>The <i>calc</i> language is a C-like language. The language includes commands such as variable declarations, expressions, tests, labels, loops, file operations, function calls. These commands are very similar to their counterparts in C.</p>
<p>The language also include a number of commands particular to <i>calc</i> itself. These include commands such as function definition, help, reading in resource files, dump files to a file, error notification, configuration control and status.</p>
<p>For more information use the following <b>calc</b> command:</p>
<p> <br/> help command <br/> help statement <br/> help expression <br/> help operator <br/> help config <br/>
</p>
 <h2>FILES</h2>
<dl> 
<dt>/usr/bin/calc</dt> 
<dd>calc binary  </dd> 
<dt>/usr/share/doc/calc/examples/*</dt> 
<dd>calc shell scripts  </dd> 
<dt>/usr/lib/*.cal</dt> 
<dd>calc standard resource files  </dd> 
<dt>/usr/lib/help/*</dt> 
<dd>help files  </dd> 
<dt>/usr/lib/bindings</dt> 
<dd>non-GNU-readline command line editor bindings  </dd> 
<dt>/usr/include/calc/*.h</dt> 
<dd>include files for C interface use  </dd> 
<dt>/usr/lib/libcalc.a</dt> 
<dd>calc binary link library  </dd> 
<dt>/usr/lib/libcustcalc.a</dt> 
<dd>custom binary link library  </dd> 
<dt>/usr/share/calc/custom/*.cal</dt> 
<dd>custom resource files  </dd> 
<dt>/usr/share/calc/custhelp/*</dt> 
<dd>custom help files   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>CALCPATH</dt> 
<dd>A :-separated list of directories used to search for calc resource filenames that do not begin with /, ./ or ~. <p>Default value: .:./cal:~/.cal:/usr/local/share/calc:/usr/share/calc:/usr/share/calc/custom</p>  </dd> 
<dt>CALCRC</dt> 
<dd>On startup (unless -h or -q was given on the command line), <b>calc</b> searches for files along this :-separated environment variable. <p>Default value: ./.calcinit:~/.calcrc:/usr/local/share/calc/startup:/usr/share/calc/startup</p>  </dd> 
<dt>CALCBINDINGS</dt> 
<dd>On startup (unless <i>-h</i> or <i>-q</i> was given on the command line, or <i>-m</i> disallows opening files for reading), <b>calc</b> reads key bindings from the filename specified by this environment variable. The key binding file is searched for along the $CALCPATH list of directories. <p>Default value: binding</p> <p>This variable is not used if calc was compiled with GNU-readline support. In that case, the standard readline mechanisms (see <a href="/docs/linux/man/3-readline/">readline</a>(3)) are used.</p>  </dd> 
<dt>CALCHISTFILE</dt> 
<dd>Location of the calc history file. <p>Default value: ~/.calc_history</p> <p>This variable is not used if calc was compiled with GNU-readline support.</p>  </dd> 
<dt>CALCHELP</dt> 
<dd>Location of the calc help directory. <p>Default value: /usr/share/calc/help</p>  </dd> 
<dt>CALCCUSTOMHELP</dt> 
<dd>Location of the calc custom help directory. <p>Default value: /usr/share/calc/custhelp</p>   </dd>
</dl> <h2>CREDIT</h2>
<p>The main chunk of <b>calc</b> was written by David I. Bell.</p>
<p>The <b>calc</b> primary mirror, and calc bug report processing is performed by Landon Curt Noll.</p>
<p>Landon Curt Noll maintains the master reference source, performs release control functions as well as other calc maintenance functions.</p>
<p>Thanks for suggestions and encouragement from Peter Miller, Neil Justusson, and Landon Noll.</p>
<p>Thanks to Stephen Rothwell for writing the original version of hist.c which is used to do the command line editing.</p>
<p>Thanks to Ernest W. Bowen for supplying many improvements in accuracy and generality for some numeric functions. Much of this was in terms of actual code which I gratefully accepted. Ernest also supplied the original text for many of the help files.</p>
<p>Portions of this program are derived from an earlier set of public domain arbitrarily precision routines which was posted to the net around 1984. By now, there is almost no recognizable code left from that original source.</p>
 <h2>COPYING / CALC GNU LESSER GENERAL PUBLIC LICENSE</h2>
<p>Calc is open software, and is covered under version 2.1 of the GNU Lesser General Public License. You are welcome to change it and/or distribute copies of it under certain conditions. The calc commands:</p>

<pre>help copyright
help copying
help copying-lgpl
help credit</pre><p>should display the contents of the COPYING and COPYING-LGPL files. Those files contain information about the calc's GNU Lesser General Public License, and in particular the conditions under which you are allowed to change it and/or distribute copies of it.</p>
<p>You should have received a copy of the version 2.1 of the GNU Lesser General Public License. If you do not have these files, write to:</p>

<pre>Free Software Foundation, Inc.
51 Franklin Street
Fifth Floor
Boston, MA  02110-1301
USA</pre><p>Calc is copyrighted in several different ways. These ways include:</p>

<pre>Copyright (C) year  David I. Bell
Copyright (C) year  David I. Bell and Landon Curt Noll
Copyright (C) year  David I. Bell and Ernest Bowen
Copyright (C) year  David I. Bell, Landon Curt Noll and Ernest Bowen
Copyright (C) year  Landon Curt Noll
Copyright (C) year  Ernest Bowen and Landon Curt Noll
Copyright (C) year  Ernest Bowen
Copyright (C) year  Petteri Kettunen and Landon Curt Noll
Copyright (C) year  Christoph Zurnieden
Copyright (C) year  Landon Curt Noll and Thomas Jones-Low
Copyright (C) year  Klaus Alexander Seistrup and Landon Curt Noll</pre><p>This man page is:</p>

<pre>Copyright (C) 1999-2023  Landon Curt Noll</pre><p>and is covered under version 2.1 GNU Lesser General Public License.</p>
<p>A few files in calc are covered under &quot;The Unlicense&quot;. For more information on this license, see:</p>

<pre>https://unlicense.org</pre>
 <h2>CALC QUESTIONS</h2>
<p>To ask the calc maintainers a general question about calc, see the output of the following calc command:</p>

<pre>; help question</pre>
<p>or read the source file:</p>

<pre>QUESTIONS</pre>

<p>or visit the following URL:</p>

<pre>https://github.com/lcn2/calc/blob/master/QUESTIONS</pre>
 <h2>BUG REPORTS / BUG FIXES</h2>
<p>To inform the calc maintainers about a bug, or to submit a bug fix, see the output of the following calc command:</p>

<pre>; help bugs</pre>
<p>or read the source file:</p>

<pre>BUGS</pre>
<p>or visit the following URL:</p>

<pre>https://github.com/lcn2/calc/blob/master/BUGS</pre>
 <h2>CONTRIBUTING CODE TO CALC</h2>
<p><i>Calc</i> is open source. You are welcome to contribute code to calc, or submit bug fixes to to calc.</p>
<p>To contribute code to calc, please see see the output of the following calc command:</p>

<pre>; help contrib</pre>

<p>or read the source file:</p>

<pre>CONTRIB-CODE</pre>
<p>or visit the following URL:</p>

<pre>https://github.com/lcn2/calc/blob/master/CONTRIB-CODE</pre>
 <h2>CALC WEB SITE</h2>
<p>Landon Noll maintains the <b>calc</b> web site is located at:</p>
<p> <br/> www.isthe.com/chongo/tech/comp/calc/ <br/>
</p>
 <h2>CALC SOURCE CODE</h2>
<p>The latest version of calc source code may be obtained at the following GitHub repo:</p>
<p> <br/> https://github.com/lcn2/calc <br/>
</p>
<p>The very latest calc source is found at the top master branch.</p>

<p>You may download the calc releases from:</p>
<p> <br/> https://github.com/lcn2/calc/releases <br/>
</p>
<p>The releases marked <b>((Pre-release))</b> are beta releases.</p>
<p>The most recent release that is NOT marked <b>((Pre-release))</b> is the recommended stable release.</p>
