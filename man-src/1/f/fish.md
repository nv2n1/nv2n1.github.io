---

title: "fish(1)"
name: "fish"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish/"
description: "fish – the friendly interactive shell"
---

<p>fish – the friendly interactive shell</p> <h2>SYNOPSIS</h2>
<pre><code>fish [OPTIONS] [FILE [ARG ...]]
fish [OPTIONS] [-c COMMAND [ARG ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>fish</b> is a command-line shell written mainly with interactive use in mind. This page briefly describes the options for invoking <b>fish</b>. The full manual &lt;#intro&gt; is available in HTML by using the <b>help</b> command from inside fish, and in the <i>fish-doc(1)</i> man page. The tutorial &lt;&gt; is available as HTML via <b>help tutorial</b> or in <i>man fish-tutorial</i>.</p>
<p>The following options are available:</p> <dl> 
<dt><b>-c</b> or <b>--command=COMMAND</b></dt> 
<dd>Evaluate the specified commands instead of reading from the commandline. Any additional positional arguments are used as <b>$argv</b>.</dd> 
<dt><b>-C</b> or <b>--init-command=COMMANDS</b></dt> 
<dd>Evaluate specified commands after reading the configuration but before executing command specified by <b>-c</b> or reading interactive input.</dd> 
<dt><b>-d</b> or <b>--debug=DEBUG_CATEGORIES</b></dt> 
<dd>Enables debug output and specify a pattern for matching debug categories. See Debugging below for details.</dd> 
<dt><b>-o</b> or <b>--debug-output=DEBUG_FILE</b></dt> 
<dd>Specifies a file path to receive the debug output, including categories and <b>fish_trace</b> &lt;#envvar-fish_trace&gt;. The default is standard error.</dd> 
<dt><b>-i</b> or <b>--interactive</b></dt> 
<dd>The shell is interactive.</dd> 
<dt><b>-l</b> or <b>--login</b></dt> 
<dd>Act as if invoked as a login shell.</dd> 
<dt><b>-N</b> or <b>--no-config</b></dt> 
<dd>Do not read configuration files.</dd> 
<dt><b>-n</b> or <b>--no-execute</b></dt> 
<dd>Do not execute any commands, only perform syntax checking.</dd> 
<dt><b>-p</b> or <b>--profile=PROFILE_FILE</b></dt> 
<dd>when <b>fish</b> exits, output timing information on all executed commands to the specified file. This excludes time spent starting up and reading the configuration.</dd> 
<dt><b>--profile-startup=PROFILE_FILE</b></dt> 
<dd>Will write timing for <b>fish</b> startup to specified file.</dd> 
<dt><b>-P</b> or <b>--private</b></dt> 
<dd>Enables private mode &lt;#private-mode&gt;: <b>fish</b> will not access old or store new history.</dd> 
<dt><b>--print-rusage-self</b></dt> 
<dd>When <b>fish</b> exits, output stats from getrusage.</dd> 
<dt><b>--print-debug-categories</b></dt> 
<dd>Print all debug categories, and then exit.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>-f</b> or <b>--features=FEATURES</b></dt> 
<dd>Enables one or more comma-separated feature flags &lt;#featureflags&gt;.</dd>
</dl><p>The <b>fish</b> exit status is generally the exit status of the last foreground command &lt;#variables-status&gt;.</p> <h2>DEBUGGING</h2>
<p>While fish provides extensive support for debugging fish scripts &lt;#debugging&gt;, it is also possible to debug and instrument its internals. Debugging can be enabled by passing the <b>--debug</b> option. For example, the following command turns on debugging for background IO thread events, in addition to the default categories, i.e. <i>debug</i>, <i>error</i>, <i>warning</i>, and <i>warning-path</i>:</p> 
<pre>&gt; fish --debug=iothread
</pre>
<p>Available categories are listed by <b>fish --print-debug-categories</b>. The <b>--debug</b> option accepts a comma-separated list of categories, and supports glob syntax. The following command turns on debugging for <i>complete</i>, <i>history</i>, <i>history-file</i>, and <i>profile-history</i>, as well as the default categories:</p> 
<pre>&gt; fish --debug='complete,*history*'
</pre>
<p>Debug messages output to stderr by default. Note that if <b>fish_trace</b> &lt;#envvar-fish_trace&gt; is set, execution tracing also outputs to stderr by default. You can output to a file using the <b>--debug-output</b> option:</p> 
<pre>&gt; fish --debug='complete,*history*' --debug-output=/tmp/fish.log --init-command='set fish_trace on'
</pre>
<p>These options can also be changed via the <b>FISH_DEBUG</b> &lt;#envvar-FISH_DEBUG&gt; and <b>FISH_DEBUG_OUTPUT</b> &lt;#envvar-FISH_DEBUG_OUTPUT&gt; variables. The categories enabled via <b>--debug</b> are <i>added</i> to the ones enabled by $FISH_DEBUG, so they can be disabled by prefixing them with <b>-</b> (<b>reader-*,-ast*</b> enables reader debugging and disables ast debugging).</p>
<p>The file given in <b>--debug-output</b> takes precedence over the file in <b>FISH_DEBUG_OUTPUT</b> &lt;#envvar-FISH_DEBUG_OUTPUT&gt;.</p> <h2>EXAMPLES</h2>
<p>To just start fish:</p> 
<pre>fish
</pre>
<p>To run a file with fish:</p> 
<pre>fish /path/to/script.fish
</pre>
<p>To run some commands with fish:</p> 
<pre>fish -c 'echo Hi there!'
</pre>
<p>You can also pass arguments to those commands:</p> 
<pre>&gt; fish -c 'printf %s\n $argv' &quot;first line&quot; &quot;second line&quot;
first line
second line
</pre>
<p>To run a script, except read this other file first:</p> 
<pre>fish --init-cmd &quot;source otherfile&quot; script.fish
</pre>
<p>To profile &lt;#profiling&gt; fish's startup and find what takes the most time in your configuration:</p> 
<pre>fish --profile-startup /tmp/start.prof -ic exit
sort -nk2 /tmp/start.prof
</pre>
<h2>Copyright</h2>
<p>fish-shell developers</p>
