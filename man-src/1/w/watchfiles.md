---
title: "watchfiles(1)"
name: "watchfiles"
section: "1"
letter: "w"
url: "/docs/linux/man/1-watchfiles/"
description: "watchfiles – Simple, modern and high performance file watching"
---

<p>watchfiles - Simple, modern and high performance file watching</p> <h2>Synopsis</h2>
<p>watchfiles [--ignore-paths &lt;IGNORE_PATHS&gt;] [--target-type (command | function | auto)] [--filter &lt;FILTER&gt;] [--args &lt;ARGS&gt;] [--verbose] [--non-recursive] [--verbosity (warning | info | debug)] [--sigint-timeout &lt;SIGINT_TIMEOUT&gt;] [--grace-period &lt;GRACE_PERIOD&gt;] [--sigkill-timeout &lt;SIGKILL_TIMEOUT&gt;] [--ignore-permission-denied] target [paths ...]</p><pre><code>watchfiles (-h | --help)
watchfiles (-V | --version)</code></pre><h2>Description</h2>
<p><i>watchfiles</i> watches one or more directories and executes either a Shell command or a Python function on file changes.</p> <h2>Arguments</h2>
<pre><i>target</i>  Command or dotted function path to run
<i>paths</i>   Filesystem paths to watch, defaults to current directory</pre>
 <h2>Options</h2>
<pre><b>-h</b> | <b>--help</b>
Show this help message and exit
</pre>

<pre><b>--ignore-paths</b> <i>&lt;IGNORE_PATHS&gt;</i>
Specify directories to ignore, to ignore multiple paths use a comma as
separator, e.g. &quot;env&quot; or &quot;env,node_modules&quot;
</pre>

<pre><b>--target-type</b> (<i>command</i> | <i>function</i> | <i>auto</i>)
Whether the target should be intercepted as a shell command or a Python
function, defaults to &quot;auto&quot; which infers the target type from the target
string
</pre>

<pre><b>--filter</b> <i>&lt;FILTER&gt;</i>
Which files to watch, defaults to &quot;default&quot; which uses the
&quot;DefaultFilter&quot;, &quot;python&quot; uses the &quot;PythonFilter&quot;, &quot;all&quot; uses no filter,
any other value is interpreted as a Python function/class path which is
imported
</pre>

<pre><b>--args</b> <i>&lt;ARGS&gt;</i>
Arguments to set on sys.argv before calling target function, used only if
the target is a function
</pre>

<pre><b>--verbose</b>
Set log level to &quot;debug&quot;, wins over <b>--verbosity</b>
</pre>

<pre><b>--non-recursive</b>
Do not watch for changes in sub-directories recursively
</pre>

<pre><b>--verbosity</b> (<i>warning</i> | <i>info</i> | <i>debug</i>)
Log level, defaults to &quot;info&quot;
</pre>

<pre><b>--sigint-timeout</b> <i>&lt;SIGINT_TIMEOUT&gt;</i>
How long to wait for the sigint timeout before sending sigkill.
</pre>

<pre><b>--grace-period</b> <i>&lt;GRACE_PERIOD&gt;</i>
Number of seconds after the process is started before watching for
changes.
</pre>

<pre><b>--sigkill-timeout</b> <i>&lt;SIGKILL_TIMEOUT&gt;</i>
How long to wait for the sigkill timeout before issuing a timeout
exception.
</pre>

<pre><b>--ignore-permission-denied</b>
Ignore permission denied errors while watching files and directories.
</pre>

<pre><b>-V</b> | <b>--version</b>
Show program's version number and exit
</pre>
 <h2>Examples</h2>
<p>Watching the current directory and calling a Python function:</p> <p>$ watchfiles foobar.main</p><p>Watching Python files in two local directories and calling a Shell command:</p> <p>$ watchfiles --filter python 'pytest --lf' src tests</p><h2>Bugs</h2>
<p>Bugs can be reported to your distribution's bug tracker or upstream at &lt;https://github.com/samuelcolvin/watchfiles/issues&gt;</p> <h2>Author</h2>
<p>Louis-Philippe Véronneau</p>
