---
title: "runawk(1)"
name: "runawk"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runawk/"
description: "runawk – wrapper for AWK interpreter"
---

<p>runawk – wrapper for AWK interpreter</p> <h2>SYNOPSIS</h2>
<p>runawk [options] program_file</p><p>runawk -e program</p><h2>MOTIVATION</h2>
<p>After years of using AWK for programming I've found that despite of its simplicity and limitations AWK is good enough for scripting a wide range of different tasks. AWK is not as poweful as their bigger counterparts like Perl, Ruby, TCL and others but it has their own advantages like compactness, simplicity and availability on almost all UNIX-like systems. I personally also like its data-driven nature and token orientation, very useful techniques for text processing utilities.</p>
<p>Unfortunately awk interpreters lacks some important features and sometimes do not work as good as they could do.</p>
<p>Problems I see (some of them, of course)</p>
<dl> 
<dt>1.</dt> 
<dd>AWK lacks support for modules. Even if I create small programs, I often want to use functions created earlier and already used in other scripts. That is, it whould great to organise functions into so called libraries (modules).</dd> 
<dt>2.</dt> 
<dd>In order to pass arguments to &quot;#!/usr/bin/awk -f&quot; script (not to awk interpreter), it is necessary to prepend a list of arguments with -- (two minus signes). In my view, this looks badly. Also such behaviour violates POSIX/SUS &quot;Utility Syntax Guidelines&quot;. <p>Example:</p> <p>awk_program:</p>  <pre>    #!/usr/bin/awk -f
    BEGIN {
       for (i=1; i &lt; ARGC; ++i){
          printf &quot;ARGV [%d]=%s\n&quot;, i, ARGV [i]
       }
    }
    </pre> <p>Shell session:</p>  <pre>    % awk_program --opt1 --opt2
    /usr/bin/awk: unknown option --opt1 ignored
    /usr/bin/awk: unknown option --opt2 ignored
    % awk_program -- --opt1 --opt2
    ARGV [1]=--opt1
    ARGV [2]=--opt2
    %
    </pre> <p>In my opinion <i>awk_program</i> script should work like this</p>  <pre>    % awk_program --opt1 --opt2
    ARGV [1]=--opt1
    ARGV [2]=--opt2
    %
    </pre> </dd> 
<dt>3.</dt> 
<dd>When &quot;#!/usr/bin/awk -f&quot; script handles arguments (options) and wants to read from stdin, it is necessary to add /dev/stdin (or `-') as a last argument explicitly. <p>Example:</p> <p>awk_program:</p>  <pre>    #!/usr/bin/awk -f
    BEGIN {
       if (ARGV [1] == &quot;--flag&quot;){
          flag = 1
          ARGV [1] = &quot;&quot; # to not read file named &quot;--flag&quot;
       }
    }
    {
       print &quot;flag=&quot; flag &quot; $0=&quot; $0
    }
    </pre> <p>Shell session:</p>  <pre>    % echo test | awk_program -- --flag
    % echo test | awk_program -- --flag /dev/stdin
    flag=1 $0=test
    %
    </pre> <p>Ideally <i>awk_program</i> should work like this</p>  <pre>    % echo test | awk_program --flag
    flag=1 $0=test
    %
    </pre> </dd> 
<dt>4.</dt> 
<dd><b><a href="/docs/linux/man/1-igawk/">igawk</a></b>(1) which is shipped with GNU awk can not be used in shebang. On most (all?) UNIXes scripts beginning with  <pre>    #!/usr/local/bin/igawk -f
    </pre> <p>will not work.</p> </dd>
</dl>
<p><b>runawk</b> was created to solve all these problems</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Turn on a debugging mode.</dd> 
<dt><b>-e</b> <i>program</i></dt> 
<dd>Specify program. If <i>-e</i> is not specified, the AWK code is read from <i>program_file</i>.</dd> 
<dt><b>-f</b> <i>awk_module</i></dt> 
<dd>Activate <i>awk_module</i>. This works the same way as  <pre>    #use &quot;awk_module.awk&quot;
    </pre> <p>directive in the code. Multiple <b>-f</b> options are allowed.</p> </dd> 
<dt><b>-F</b> <i>fs</i></dt> 
<dd>Set the input field separator FS to the regular expression <i>fs</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help information.</dd> 
<dt><b>-t</b></dt> 
<dd>If this option is applied, a temporary directory is created by <b>runawk</b> and path to it is passed to <b>awk</b> child process. Temporary directory is created under ${RUNAWK_TMPDIR} (if it is set), or ${TMPDIR} (if it is set) or /tmp directory otherwise. If <i>#use &quot;tmpfile.awk&quot;</i> is detected in a program this option is activated automatically.</dd> 
<dt><b>-T</b></dt> 
<dd>Set FS to TAB character. This is equivalent to <b>-F'\t'</b></dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-v</b> <i>var</i>=<i>val</i></dt> 
<dd>Assign the value <i>val</i> to the variable <i>var</i> before execution of the program begins.</dd>
</dl> <h2>DETAILS/INTERNALS</h2> <h3>Standalone script</h3>
<p>Under UNIX-like OS-es you can use <b>runawk</b> by beginning your script with</p>

<pre>   #!/usr/local/bin/runawk
</pre>
<p>line or something like this instead of</p>

<pre>   #!/usr/bin/awk -f
</pre>
<p>or similar.</p> <h3>AWK modules</h3>
<p>In order to activate modules you should add them into awk script like this</p>

<pre>  #use &quot;module1.awk&quot;
  #use &quot;module2.awk&quot;
</pre>
<p>that is the line that specifies module name is treated as a comment line by normal AWK interpreter but is processed by <b>runawk</b> especially.</p>
<p>Unless you run <b>runawk</b> with option <b>-e</b>, <i>#use</i> must begin with column 0, that is no spaces or tabs symbols are allowed before it and no symbols are allowed between <i>#</i> and <i>use</i>.</p>
<p>Also note that AWK modules can also &quot;use&quot; another modules and so forth. All them are collected in a depth-first order and each one is added to the list of awk interpreter arguments prepanded with -f option. That is <i>#use</i> directive is *NOT* similar to <i>#include</i> in C programming language, runawk's module code is not inserted into the place of <i>#use</i>. Runawk's modules are closer to Perl's &quot;use&quot; command. In case some module is mentioned more than once, only one -f will be added for it, i.e duplications are removed automatically.</p>
<p>Position of <i>#use</i> directive in a source file does matter, i.e. the earlier module is mentioned, the earlier -f will be generated for it.</p>
<p>Example:</p>

<pre>  file prog:
     #!/usr/local/bin/runawk
     #use &quot;A.awk&quot;
     #use &quot;B.awk&quot;
     #use &quot;E.awk&quot;
     PROG code
     ...
  file B.awk:
     #use &quot;A.awk&quot;
     #use &quot;C.awk&quot;
     B code
     ...
  file C.awk:
     #use &quot;A.awk&quot;
     #use &quot;D.awk&quot;
     C code
     ...
  A.awk and D.awk don't contain #use directive
</pre>
<p>If you run</p>

<pre>  runawk prog file1 file2
</pre>
<p>or</p>

<pre>  /path/to/prog file1 file2
</pre>
<p>the following command</p>

<pre>  awk -f A.awk -f D.awk -f C.awk -f B.awk -f E.awk -f prog -- file1 file2
</pre>
<p>will actually run.</p>
<p>You can check this by running</p>

<pre>  runawk -d prog file1 file2
</pre> <h3>Module search strategy</h3>
<p>Modules are first searched in a directory where main program (or module in which #use directive is specified) is placed. If it is not found there, then AWKPATH environment variable is checked. AWKPATH keeps a colon separated list of search directories. Finally, module is searched in system runawk modules directory, by default PREFIX/share/runawk but this can be changed at compile time.</p>
<p>An absolute path to the module can also be specified.</p> <h3>Program as an argument</h3>
<p>Like some other interpreters <b>runawk</b> can obtain the script from a command line like this</p>

<pre> /path/to/runawk -e '
 #use &quot;alt_assert.awk&quot;
 {
   assert($1 &gt;= 0 &amp;&amp; $1 &lt;= 10, &quot;Bad value: &quot; $1)
   # your code below
   ...
 }'
</pre>
<p><b>runawk</b> can also be used for writing oneliners</p>

<pre> runawk -f abs.awk -e 'BEGIN {print abs(-1)}'
</pre> <h3>Selecting a preferred AWK interpreter</h3>
<p>For some reason you may prefer one AWK interpreter or another. The reason may be efficiency for a particular task, useful but not standard extensions or enything else. To tell <b>runawk</b> what AWK interpreter to use, one can use <i>#interp</i> directive</p>

<pre>  file prog:
     #!/usr/local/bin/runawk
     #use &quot;A.awk&quot;
     #use &quot;B.awk&quot;
     #interp &quot;/usr/pkg/bin/nbawk&quot;
     # your code here
     ...
</pre>
<p>Note that <i>#interp</i> directive should also begin with column 0, no spaces are allowed before it and between <i>#</i> and <i>interp</i>.</p>
<p>Sometimes it also makes sense to give users ability to select their preferred AWK interpreter without changing the source code. In <b>runawk</b> it is possible using special directive <i>#interp-var</i> which sets an environment variable name assignable by user that specifies an AWK interpreter. For example, the following script</p>

<pre>  file foobar:
     #!/usr/bin/env runawk
     #interp-var &quot;FOOBAR_AWK&quot;
     BEGIN {
        print &quot;This is a FooBar application&quot;
     }
</pre>
<p>can be run as</p>

<pre>     env FOOBAR_AWK=mawk foobar
</pre>
<p>or just</p>

<pre>     foobar
</pre>
<p>In the former case <b>mawk</b> will be used as AWK interpreter, in the latter -- the default AWK interpreter.</p> <h3>Using existing modules only</h3>
<p>In UNIX world it is common practise to write configuration files in a programming language of the application. That is, if application is written in Bourne shell, configuration files for such application are often written in Bourne as well. Using RunAWK one can do the same for applications written in AWK. For example, the following code will use ~/.foobarrc file if it exists otherwise /etc/foobar.conf will be used if it exists.</p>

<pre>  file foobar:
    #!/usr/bin/env runawk
    #safe-use &quot;~/.foobarrc&quot; &quot;/etc/foobar.conf&quot;
    BEGIN {
      print foo, bar, baz
    }
  file ~/.foobarrc:
    BEGIN {
      foo = &quot;foo10&quot;
      bar = &quot;bar20&quot;
      baz = 123
    }
</pre>
<p>Of course, <i>#safe-use</i> directive may be used for other purposes as well. <i>#safe-use</i> directive accepts as much modules as you want, but at most one can be included using awk option -f, others are silently ignored, also note that modules are analysed from left to right. Leading tilde in the module name is replaced with user's home directory. Another example:</p>

<pre>  file foobar:
    #!/usr/bin/env runawk
    #use &quot;/usr/share/foobar/default.conf&quot;
    #safe-use &quot;~/.foobarrc&quot; &quot;/etc/foobar.conf&quot;
    your code is here
</pre>
<p>Here the default settings are set in /usr/share/foobar/default.conf, and configuration files (if any) are used for overriding them.</p> <h3>Setting environment</h3>
<p>In some cases you may want to run AWK interpreter with a specific environment. For example, your script may be oriented to process ASCII text only. In this case you can run AWK with LC_CTYPE=C environment and use regexp ranges.</p>
<p><b>runawk</b> provides <i>#env</i> directive for this. String inside double quotes is passed to <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3) libc function.</p>
<p>Example:</p>

<pre>  file prog:
     #!/usr/local/bin/runawk
     #env &quot;LC_ALL=C&quot;
     $1 ~ /^[A-Z]+$/ { # A-Z is valid if LC_CTYPE=C
         print $1
     }
</pre> <h2>EXIT STATUS</h2>
<p>If AWK interpreter exits normally, <b>runawk</b> exits with its exit status. If AWK interpreter was killed by signal, <b>runawk</b> exits with exit status 128+signal.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>AWKPATH</i></dt> 
<dd>Colon separated list of directories where <b>awk</b> modules are searched.</dd> 
<dt><i>RUNAWK_AWKPROG</i></dt> 
<dd>Sets the path to the AWK interpreter, used by default, i.e. this variable overrides the compile-time default. Note that #interp directive overrides this.</dd> 
<dt><i>RUNAWK_KEEPTMP</i></dt> 
<dd>If set, temporary files are not deleted.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 2007-2014 Aleksey Cheusov &lt;vle@gmx.net&gt;</p> <h2>BUGS/FEEDBACK</h2>
<p>Please send any comments, questions, bug reports etc. to me by e-mail or register them at sourceforge project home. Feature requests are also welcomed.</p> <h2>HOME</h2>
<p>&lt;http://sourceforge.net/projects/runawk/&gt;</p> <h2>SEE ALSO <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1)</h2>
