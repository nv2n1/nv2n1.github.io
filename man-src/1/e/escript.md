---
title: "escript(1)"
name: "escript"
section: "1"
letter: "e"
url: "/docs/linux/man/1-escript/"
description: "escript – Run a script written in Erlang"
---

<p>escript – Run a script written in Erlang</p> <h2>SYNOPSIS</h2>
<pre><code>script-name [arg1 arg2...]</code></pre><h2>DESCRIPTION</h2>
<p><i>escript</i> provides support for running short Erlang programs without having to compile them first, and an easy way to retrieve the command-line arguments. <i>escript</i>s are created by either writing them by hand or using <i>escript:create/2</i>.</p>

<p>escripts are run by directly invoking them (does not work on Windows):</p>

<dl> 
 
<dd> <pre>script-name [arg1 arg2...]
    </pre>  </dd>
</dl>
<p>or by calling the <i>escript</i> program (works on all platforms):</p>

<dl> 
 
<dd> <pre>escript [escript-flags] script-name.escript [arg1 arg2...]
    </pre>  </dd>
</dl>
<p>For example:</p>

<dl> 
 
<dd> <pre>$ chmod u+x factorial
$ cat factorial
    </pre>  </dd> 
 
<dd> <pre>#!/usr/bin/env escript
%% -*- erlang -*-
%%! -sname factorial -mnesia debug verbose
main([String]) -&gt;
    try
        N = list_to_integer(String),
        F = fac(N),
        io:format(&quot;factorial ~w = ~w\n&quot;, [N,F])
    catch
        _:_ -&gt;
            usage()
    end;
main(_) -&gt;
    usage().
usage() -&gt;
    io:format(&quot;usage: factorial integer\n&quot;),
    halt(1).
fac(0) -&gt; 1;
fac(N) -&gt; N * fac(N-1).
    </pre>  </dd> 
 
<dd> <pre>$ ./factorial 5
factorial 5 = 120
$ ./factorial
usage: factorial integer
$ ./factorial five
usage: factorial integer
    </pre>  </dd>
</dl>
<p>The header of the Erlang script in the example differs from a normal Erlang module. The first line is intended to be the interpreter line, which invokes <i>escript</i>.</p>

<p>However, if you invoke the <i>escript</i> as follows, the contents of the first line do not matter, but it cannot contain Erlang code as it will be ignored:</p>

<dl> 
 
<dd> <pre>$ escript factorial 5
    </pre>  </dd>
</dl>
<p>The second line in the example contains an optional directive to the <i>Emacs</i> editor, which causes it to enter the major mode for editing Erlang source files. If the directive is present, it must be located on the second line.</p>

<p>If a comment selecting the encoding exists, it can be located on the second line.</p>

<p><b>NOTE: </b>The encoding specified by the above mentioned comment applies to the script itself. The encoding of the I/O-server, however, must be set explicitly as follows:</p>

<dl> 
 
<dd> <pre>io:setopts([{encoding, latin1}])
    </pre>  </dd>
</dl>
<p>The default encoding of the I/O-server for <i>standard_io</i> is <i>unicode</i> if its supported. (see section Summary of Options) in the STDLIB User's Guide.</p>

<p>On the third line (or second line depending on the presence of the Emacs directive), arguments can be specified to the emulator, for example:</p>

<dl> 
 
<dd> <pre>%%! -sname factorial -mnesia debug verbose
    </pre>  </dd>
</dl>
<p>Such an argument line must start with <i>%%!</i> and the remaining line is interpreted as arguments to the emulator.</p>

<p>If you know the location of the <i>escript</i> executable, the first line can directly give the path to <i>escript</i>, for example:</p>

<dl> 
 
<dd> <pre>#!/usr/local/bin/escript
    </pre>  </dd>
</dl>
<p>As any other type of scripts, Erlang scripts do not work on Unix platforms if the execution bit for the script file is not set. (To turn on the execution bit, use <i>chmod +x script-name</i>.)</p>

<p>The remaining Erlang script file can either contain Erlang <i>source code</i>, an <i>inlined beam file</i>, or an <i>inlined archive file</i>.</p>

<p>An Erlang script file must always contain the <i>main/1</i> function. When the script is run, the <i>main/1</i> function is called with a list of strings representing the arguments specified to the script (not changed or interpreted in any way).</p>

<p>If the <i>main/1</i> function in the script returns successfully, the exit status for the script is <i>0</i>. If an exception is generated during execution, a short message is printed and the script terminates with exit status <i>127</i>.</p>

<p>To return your own non-zero exit code, call <i>halt(ExitCode)</i>, for example:</p>

<dl> 
 
<dd> <pre>halt(1).
    </pre>  </dd>
</dl>
<p>To retrieve the pathname of the script, call <i>escript:script_name/0</i> from your script (the pathname is usually, but not always, absolute).</p>

<p>If the file contains source code (as in the example above), it is processed by the <i>epp</i> preprocessor. This means that you, for example, can use predefined macros (such as <i>?MODULE</i>) and include directives like the <i>-include_lib</i> directive. For example, use</p>

<dl> 
 
<dd> <pre>-include_lib(&quot;kernel/include/file.hrl&quot;).
    </pre>  </dd>
</dl>
<p>to include the record definitions for the records used by function <i>file:read_link_info/1</i>. You can also select encoding by including an encoding comment here, but if a valid encoding comment exists on the second line, it takes precedence.</p>

<p>The script is checked for syntactic and semantic correctness before it is run. If there are warnings (such as unused variables), they are printed and the script will still be run. If there are errors, they are printed and the script will not be run and its exit status is <i>127</i>.</p>

<p>Both the module declaration and the export declaration of the <i>main/1</i> function are optional.</p>

<p>By default, the script will be compiled by the Erlang compiler.</p>

<p>It is possible to force it to be interpreted by including the following line somewhere in the script file:</p>

<dl> 
 
<dd> <pre>-mode(interpret).
    </pre>  </dd>
</dl>
<p>Execution of interpreted code is slower than compiled code, and some language constructs will not work, but there is no requirement for the Erlang compiler application to be available.</p>

<p><b>CHANGE: </b>Before Erlang/OTP 27 the script would be interpreted by default.</p>

 <h3>Precompiled escripts</h3>
<p>A script can also contains precompiled <i>beam</i> code. To create a precompiled escript it is recommended that you use <i>escript:create/2</i>. In a precompiled script, the interpretation of the script header is the same as in a script containing source code. This means that you can make a <i>beam</i> file executable by prepending the file with the lines starting with <i>#!</i> and <i>%%!</i> mentioned above. In a precompiled script, the <i>main/1</i> function must be exported.</p>

<p>Another option is to have an entire Erlang archive in the script. In an archive script, the interpretation of the script header is the same as in a script containing source code. This means that you can make an archive file executable by prepending the file with the lines starting with <i>#!</i> and <i>%%!</i> mentioned above. In an archive script, the <i>main/1</i> function must be exported. By default the <i>main/1</i> function in the module with the same name as the basename of the <i>escript</i> file is invoked. This behavior can be overridden by setting flag <i>-escript main Module</i> as one of the emulator flags. <i>Module</i> must be the name of a module that has an exported <i>main/1</i> function. For more information about archives and code loading, see <i>escript</i> and <i>code</i>.</p>

<p>It is often very convenient to have a header in the escript, especially on Unix platforms. However, the header is optional, so you directly can &quot;execute&quot; an Erlang module, Beam file, or archive file without adding any header to them. But then you have to invoke the script as follows:</p>

<dl> 
 
<dd> <pre>$ escript factorial.erl 5
factorial 5 = 120
$ escript factorial.beam 5
factorial 5 = 120
$ escript factorial.zip 5
factorial 5 = 120
    </pre>  </dd>
</dl> <h3>Bundling escripts</h3>
<p>It is possible to bundle <i>escript</i>(s) with an Erlang runtime system to make it self-sufficient and relocatable. In such a standalone system, the <i>escript</i>(s) should be located in the top <i>bin</i> directory of the standalone system and given <i>.escript</i> as file extension. Further the (built-in) <i>escript</i> program should be copied to the same directory and given the script's original name (without the <i>.escript</i> extension). This will enable use of the bundled Erlang runtime system.</p>

<p>The (built-in) <i>escript</i> program first determines which Erlang runtime system to use and then starts it to execute your script. Usually the runtime system is located in the same Erlang installation as the <i>escript</i> program itself. But for standalone systems with one or more escripts it may be the case that the <i>escript</i> program in your path actually starts the runtime system bundled with the escript. This is intentional, and typically happens when the standalone system <i>bin</i> directory is not in the execution path (as it may cause its <i>erl</i> program to override the desired one) and the <i>escript</i>(s) are referred to via symbolic links from a <i>bin</i> directory in the path.</p>
 <h3>Options Accepted By escript</h3>
<p>-c</p>
<p>Compiles the escript regardless of the value of the mode attribute.</p>
 <p>-d</p>
<p>Debugs the escript. Starts the debugger, loads the module containing the <i>main/1</i> function into the debugger, sets a breakpoint in <i>main/1</i>, and invokes <i>main/1</i>. If the module is precompiled, it must be explicitly compiled with option <i>debug_info</i>.</p> <p>-i</p>
<p>Interprets the escript regardless of the value of the mode attribute.</p>
 <p>-s</p>
<p>Performs a syntactic and semantic check of the script file. Warnings and errors (if any) are written to the standard output, but the script will not be run. The exit status is <i>0</i> if any errors are found, otherwise <i>127</i>.</p> 
<p><b>NOTE: </b>The configuration of the Erlang emulator invoked by <i>escript</i> can also be controlled using the environment variables understood by <i>erl</i>.</p>
