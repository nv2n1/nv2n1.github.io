---
title: "shellia(1)"
name: "shellia"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shellia/"
description: "shellia – library for interactive shell scripts"
---

<p>shellia - library for interactive shell scripts</p> <h2>SYNOPSIS</h2>
<pre><code>script.using.shellia [-i|-s|-m] [-d debug-runtime-config] [-a] [--] [script-specific-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>shellia</b> is a library that allows one to run shell scripts interactive and helps to familiarize oneself with large shell scripts, find the cause of unexpected behaviour in shell scripts, and run shell scripts silently, while checking them <b>step</b> by <b>step</b>.</p>
<p>A <i>script.using.shellia</i> can be called with option <b>-i</b> to run in <b>interactive-mode</b>. This means that the user can start <b>steps</b> of the script.</p>
<p>If the <i>script.using.shellia</i> uses <b>check-mode</b>, output and return values of internal <b>steps</b> are checked. If something unexpected happens, the script can either stop or ask the user what to do.</p> <h2>OPTIONS</h2> <h3>General options</h3> <dl> 
<dt><b><b>-i</b></b></dt> 
<dd>use <b>interactive-mode</b></dd> 
<dt><b><b>-s</b></b></dt> 
<dd>be silent</dd> 
<dt><b><b>-m</b></b></dt> 
<dd>minimal control</dd> 
<dt><b><b>-d</b> <i>debug-runtime-config</i></b></dt> 
<dd>Turn <b>debug-mode</b> on from the beginning. You also may turn debug on and off while running in <b>interactive-mode</b>.</dd> 
<dt><b><b>-a</b></b></dt> 
<dd>Use only ascii without colour in <b>interactive-mode</b> and <b>logging-mode</b></dd>
</dl><h2>EXAMPLE</h2>
<p>Be aware that the <b>step</b> sizes in the examples listed below are only reasonable to demonstrate shellia features and for no other purpose. Please read shellia(7) <b>NOTES</b>, to learn about a reasonable <b>step</b> size.</p> <h3>Basic features</h3>
<p>On <b>debian</b> systems the following described script <i>hello_world</i> may be found at <i>/usr/share/doc/shellia/examples/hello_world</i>.</p>
<p>If called without option, it will just print the words <i>hello</i> and <i>world</i>:</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world
hello
world
</pre>
<p>If called with option <b>-i</b>, you will have some interactive choices:</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world -i
=== hello_world ===
1 echo &quot;hello&quot;
2 echo &quot;world&quot;
c continue without questionsq quit
? [1]
</pre>
<p>Entering <i>1</i> would execute the first <b>step</b> and print the word <i>hello</i>. Actually, because <i>1</i> is preselected as shown in the last line, just entering <i>RETURN</i>, would do the same. Step <i>2</i> is equivalent to <b>step</b> <i>1</i>. After <b>step</b> <i>2</i> the preselection would change to <i>q</i>. <i>q</i> means <i>quit</i> and can be pressed anytime to leave the current <b>step</b> level, Which would leave the shell script in our case. Instead of entering <i>1</i>, <i>2</i> and <i>q</i>, <i>c</i> could have been entered to continue automatically.</p>
<p>A discussion of the source of this shell script can be found in shellia(3) <b>Basic features</b>.</p> <h3>Interactive-mode</h3>
<p>In <b>Basic features</b> all <b>steps</b> shown in <b>Interactive-mode</b> have been at the same level. In <b>Interactive-mode</b> muliple levels are supported.</p>
<p>On <b>debian</b> systems the following described script <i>hello_world_fun</i> may be found at <i>/usr/share/doc/shellia/examples/hello_world_fun</i>.</p>
<p>If called without <b>shellia</b> specific option, but with the name &quot;Test User&quot;, the output will be:</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world_fun &quot;Test User&quot;
hello Test User
</pre>
<p>If additionally called with option <b>-i</b>, you will have some interactive choices:</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world_fun -i -- &quot;Test User&quot;
=== hello_world_fun ===
1 say_hello -i -- &quot;Test User&quot;
i toggle -i flag
q quit?
[1]
</pre>
<p>Entering <i>i</i> turns <b>-i</b> on and off as shown above and in the next line:</p> 
<pre>1 say_hello -- &quot;Test User&quot;
</pre>
<p>If we would press <i>1</i> while <b>-i</b> is off, the function <i>say_hello</i> would be executed at once. Pressing <i>1</i> while <b>-i</b> is on would start function <i>say_hello</i> in <b>interactive-mode</b> and display the following menu with <b>steps</b> in a deeper level:</p> 
<pre>=== hello_world_fun/say_hello ===
1 name=&quot;Test User&quot;
2 echo &quot;hello $name&quot;
c continue without questions
q quit?
[1]
</pre>
<p>In the heading we can see, the name of the current function. Because we have to start with the first <b>step</b> in this function again <i>1</i> is preselected. To run all <b>steps</b> in this function we can press <i>c</i>. After executing, we will return to the previous menu and can press <i>RETURN</i> to select the preselected <i>quit</i>.</p>
<p>A discussion of the source of this shell script can be found in shellia(3) <b>Interactive-mode</b>.</p> <h3>Debug-mode</h3>
<p>Each <i>debug-statement</i> in a <i>script-using-shellia</i> has additionally to the <b>debug-output</b> a <b>debug-statement-level</b>, and a <b>debug-statement-topic</b> with the defaults <i>1</i> and <i>none</i>.</p>
<p>At runtime the script gets a <b>debug-runtime-level</b> and a <b>debug-runtime-topic</b> list with the defaults <i>0</i> and empty.</p>
<p>The <b>debug-output</b> will be shown if the, the <b>debug-runtime-level</b> is higher or equal to the <b>debug-statement-level</b> and either the <b>debug-statement-topic</b> is in the <b>debug-runtime-topic</b> list, or the <b>debug-runtime-topic</b> list is empty.</p>
<p>On <b>debian</b> systems the example script <i>hello_world_debug</i> may be found at <i>/usr/share/doc/shellia/examples/hello_world_debug</i>.</p>
<p>In the header of the script we can read, that the used <b>debug-topics</b> are <i>none</i>, <i>start</i> and <i>end</i> and that the highest <b>debug-level</b> is 3.</p>
<p>To see all <b>debug-output</b> we can start with an empty <b>debug-runtime-topic</b> list and the very high <b>debug-runtime-level</b> <i>99</i>:</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world_debug -d 99
DEBUG main program
DEBUG say_hello function start
hello world
DEBUG say_hello function end
</pre>
<p>To see only the <b>debug-topics</b> <i>none</i> and <i>start</i> in <b>interactive-mode</b> we can call:</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world_debug -d &quot;99 none start&quot;
=== hello_world_debug ===
1 dbg &quot;main program&quot;
2 say_hello_world
d ... change dbg: 99 none start
c continue without questions
q quit
? [1]
</pre>
<p>If we now change our mind, to not see the <b>debug-topic</b> <i>start</i> anymore and to change the <b>debug-level</b> <i>2</i> we can change this by entering <i>d start 2</i> before continuing with <i>c</i>:</p> 
<pre>? [1] d start 2
=== hello_world_debug ===
1 dbg &quot;main program&quot;
2 say_hello_world
d ... change dbg: 2 none
c continue without questions
q quit
? [1] c
DEBUG main program
hello world
</pre>
<p>The <b>interactive-mode</b> can be used to turn on <b>debug-output</b> only in <b>steps</b> where we need it.</p> <h3>Log-mode</h3>
<p>If the <i>script-using-shellia</i> creates a logfile as described in shellia(3) <b>logfile-mode</b>, the created logfile has some features as shown in the example script <i>hello_world_log</i>. On <b>debian</b> systems it may be found at <i>/usr/share/doc/shellia/examples/hello_world_log</i>. The example script will automatically display the logfile at the end.</p>
<p>First we call it without options:</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world_log &quot;shellia user&quot;
hello shellia user
--- LOGFILE ---
|hello_world_log
||hello_world_log/say_hello
||s:hello shellia user
---------------
</pre>
<p>The first line shows how the script is called. The second line shows the output of the script <i>hello shellia user</i> Then the logfile is displayed in two lines starting with dashes. The first line of the logfile has one bar, indicating that we are in the first level, which is the main script in file <i>hello_world_log</i> The second line of the logfile has two bars, indicating we are in the next level, followed by the filename and the function name. The third line is from the same function and show with an <i>s:</i>, that stdout <i>hello shellia user</i> has been created by this function.</p>
<p>We will now run the same script with all debug output enabled to see debug information with the word <i>DEBUG</i> added</p> 
<pre>$ /usr/share/doc/shellia/examples/hello_world_log -d 99 &quot;shellia user&quot;
DEBUG main program begin
DEBUG function say_hello called with 1 arguments
hello shellia user
DEBUG function say_hello end
DEBUG main program end
--- LOGFILE ---
|hello_world_log
|DEBUG main program begin
||hello_world_log/say_hello
||DEBUG function say_hello called with 1 arguments
||s:hello shellia user
||DEBUG function say_hello end
|DEBUG main program end
---------------
</pre>
<p>Another way is to start in interactive mode, manually select the function with <i>2</i>, continue all steps in the function with <i>c</i> and then quit with <i>q</i>. Now also the interactive input and output will be logged and the logfile will be too large, to display it here.</p> <h3>variable in Interactive-mode</h3>
<p>If you see <i>$&lt;var&gt;</i> in interactive mode, the meaning is like <i>\${var}</i>, but you can press <b>v</b> to see the actual value of the variable. If you press <b>v</b> again, the name of the variable is shown as before.</p> <h2>NOTES</h2>
<p><b>shellia</b> is tested successful with <i>bash</i>, <i>dash</i>, <i>busybox sh</i>, <i>mksh</i> and <i>posh</i>. To use <b>shellia</b> with <i>posh</i> the nounset option (<i>set -o nounset</i> or <i>set -u</i>) is not supported because of Bug #913718 (posh can not use &quot;$@&quot; together with set -u). Because of Bug #910275 (posh does never execute an &quot;EXIT trap&quot;, if it is created with the &quot;trap&quot; command in a sub shell) remaining files named &quot;/tmp/shellia.??????????&quot; should be deleted manual, after using <b>shellia</b> with <i>posh</i>. <b>shellia</b> can not be used in <i>ksh</i>, because the shell does not support the <i>local</i> command.</p> <h2>error messages</h2>
<p><b>ERROR: ia premature exit of</b> <i>command</i> <b>unchecked output:</b> <i>unchecked output</i></p> <p>Before output of a <i>command</i> issued with <b>check-mode</b> can be printed, it will be collected and checked. If the <i>script.using.shellia</i> exits premature, the already collected <i>unchecked output</i> is printed with this error message.</p><h2>SEE ALSO</h2>
<p>shellia(3), shellia(7)</p> <h2>Author</h2>
<p>bernd.schumacher@hpe.com</p>
<p>License: GNU General Public License, version 3</p> <h2>Copyright</h2>
<p>Bernd Schumacher &lt;bernd.schumacher@hpe.com&gt; (2007-2020)</p>
