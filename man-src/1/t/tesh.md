---
title: "tesh(1)"
name: "tesh"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tesh/"
description: "tesh – testing shell"
---

<p>tesh -- testing shell</p> <h2>SYNOPSIS</h2>
<pre><code>tesh [options]... testsuite</code></pre><h2>DESCRIPTION</h2>
<p>Tesh is the testing shell, a specialized shell for running tests. It provides the specified input to the tested commands, and check that they produce the expected output and return the expected value.</p> <h2>OPTIONS</h2>
<pre>  --help              : display help
  --cd some/directory : ask tesh to switch the working directory before
                        launching the tests
  --setenv var=value  : set a specific environment variable
  --cfg arg           : add parameter --cfg=arg to each command line
  --log arg           : add parameter --log=arg to each command line
  --ignore-jenkins    : ignore all cruft generated on SimGrid
                        continuous integration servers
</pre> <h2>TEST SUITE FILE SYTAX</h2>
<p>A test suite is composed of one or several <i>command blocks</i> separated by empty lines, each of them being composed of a command to run, its input text and the expected output.</p>
<p>The first char of each line specifies the type of line according to the following list. The second char of each line is ignored.</p>

<pre> `$' command to run in foreground
 `&amp;' command to run in background
 `&lt;' input to pass to the command
 `&gt;' output expected from the command
 `!' metacommand, which can be one of:
     `timeout' &lt;integer&gt;|no
     `expect signal' &lt;signal name&gt;[|&lt;signal name&gt;]*
     `expect return' &lt;integer&gt;
     `output' &lt;ignore|display&gt;
     `output sort' [integer]
     `setenv &lt;key&gt;=&lt;val&gt;'
     `ignore' &lt;regexp&gt;
 `p' an informative message to print
 `#' a comment
</pre>
<p>If the expected output do not match the produced output, or if the command did not end as expected, Tesh provides an error message (see the OUTPUT section below) and stops.</p> <h3>Command blocks examples</h3>
<p>In a given command block, you can declare the command, its input and its expected output in the order that you see fit.</p>

<pre>    $ cat
    &lt; TOTO
    &gt; TOTO
    &gt; TOTO
    $ cat
    &lt; TOTO
    &gt; TOTO
    &lt; TOTO
    $ cat
</pre>
<p>You can group several commands together, provided that they don't have any input nor output.</p>

<pre>    $ mkdir testdir
    $ cd testdir
</pre> <h3>Enforcing the command return code</h3>
<p>By default, Tesh enforces that the tested command returns 0. If not, it fails with an appropriate message and returns <i>code+40</i> itself.</p>
<p>You specify that a given command block is expected to return another code as follows:</p>

<pre>    # This command MUST return 42
    ! expect return 42
    $ sh -e &quot;exit 42&quot;
</pre>
<p>The <i>expect return</i> construct applies only to the next command block.</p> <h3>Commands that are expected to raise signals</h3>
<p>By default, Tesh detects when the command is killed by a signal (such as SEGV on segfaults). This is usually unexpected and unfortunate. But if not, you can specify that a given command block is expected to fail with a signal as follows:</p>

<pre>    # This command MUST raise a segfault
    ! expect signal SIGSEGV
    $ ./some_failing_code
</pre>
<p>The <i>expect signal</i> construct applies only to the next command block.</p> <h3>Timeouts</h3>
<p>By default, no command is allowed to run more than 10 seconds. You can change this value as follows:</p>

<pre>    # Allow some more time to the command
    ! timeout 60
    $ ./some_longer_command
</pre>
<p>You can also disable the timeout completely by passing &quot;no&quot; as a value:</p>

<pre>    # This command will never timeout
    ! timeout no
    $ ./some_very_long_but_safe_command
</pre> <h3>Setting environment variables</h3>
<p>You can modify the environment of the tested commands as follows:</p>

<pre>    ! setenv PATH=/bin
    $ my_command
</pre>
<p>You can also set an envirmnent variable from the command line:</p>

<pre>    tesh --setenv bindir=/opt/bin/
</pre>
<p>And then use it within the tesh file:</p>

<pre>    $ ${bindir}/myprogram
</pre>
<p>Tesh also supports perl default value for undefined variables:</p>

<pre>    $ ${bindir:=/usr/bin}/myprogram
</pre> <h3>Not enforcing the expected output</h3>
<p>By default, the commands output is matched against the one expected, and an error is raised on discrepancy. Metacommands to change this:</p>
<dl> 
<dt>output ignore</dt> 
<dd>The output is completely discarded.</dd> 
<dt>output display</dt> 
<dd>The output is displayed, but no error is issued if it differs from the expected output.</dd> 
<dt>output sort</dt> 
<dd>The output and the expected output are sorted before comparison (see next section).</dd>
</dl> <h3>Sorting output</h3>
<p>If the order of the command output changes between runs, you want to sort it before enforcing that it is exactly what you expect. In SimGrid for example, this happens when parallel execution is activated: User processes are run in parallel at each timestamp, and the output is not reproducible anymore. Until you sort the lines.</p>
<p>You can sort the command output as follows:</p>

<pre>    ! output sort
    $ ./some_multithreaded_command
</pre>
<p>Sorting lines this ways often makes the tesh output very intricate, complicating the error analysis: the process logical order is defeated by the lexicographical sort.</p>
<p>The solution is to prefix each line of your output with temporal information so that lines can be grouped by timestamps. The lexicographical sort then only applies to lines that occurred at the same timestamp. Here is a SimGrid example:</p>

<pre>    # Sort only lines depending on the first 19 chars
    ! output sort 19
    $ ./some_simgrid_simulator --log=root.fmt:[%10.6r]%e(%i:%a@%h)%e%m%n
</pre>
<p>This approach may seem surprising at the first glance but it does its job:</p>
<dl> 
<dt>Every timestamps remain separated, as it should;</dt> 
 
<dt>In each timestamp, the output order of processes become reproducible: that's the lexicographical order of their name;</dt> 
 
<dt>For each process, the order of its execution is preserved: its messages within a given timestamp are not reordered.</dt> 

</dl>
<p>That way, tesh can do its job (no false positive, no false negative) despite the unpredictable order of executions of processes within a timestamp, and reported errors remain easy to analyze (execution of a given process preserved).</p>
<p>This example is very SimGrid oriented, but the feature could even be usable by others, who knows?</p> <h3>Ignoring some output</h3>
<p>Some outputted lines can be ignored by setting the ignore command followed by a regular expression:</p>

<pre>    ! ignore .*0x[0-9A-F]+\.
    $  printf 'word\nMemory address: 0x42AA42.\nanotherword\n'
    &gt; word
    &gt; anotherword
</pre> <h3>Colored and formatted text</h3>
<p>Tesh removes ANSI/VT100 control sequences from outputted text to make easier the writing of tests.</p>

<pre>    $ printf &quot;I \033[0;31mlove\033[0m tesh\n&quot;
    &gt; I love tesh
</pre> <h2>BUILTIN COMMANDS</h2> <h3>mkfile: creating a file</h3>
<p>This command creates a file of the name provided as argument, and adds the content it gets as input.</p>

<pre>  $ mkfile myFile
  &gt; some content
  &gt; to the file
</pre>
<p>It is not possible to use the cat command, as one would expect, because stream redirections are currently not implemented in Tesh.</p> <h2>BUGS, LIMITATIONS AND POSSIBLE IMPROVEMENTS</h2>
<p>The main limitation is the lack of stream redirections in the commands (&quot;&gt;&quot;, &quot;&lt;&quot; and &quot;|&quot; shell constructs and friends). The <b>mkfile</b> builtin command makes this situation bearable.</p>
<p>It would be nice if we could replace the tesh file completely with command line flags when the output is not to be verified.</p>
