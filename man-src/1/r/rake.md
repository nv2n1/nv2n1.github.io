---

title: "rake(1)"
name: "rake"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rake/"
description: "rake – make-like build utility for Ruby"
---

<p><code>rake</code> – make-like build utility for Ruby</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rake</code></td> <td>[<code>-f</code> <var>rakefile</var>] [<var>options</var>] <var>targets ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>rake</code> is a <a href="/docs/linux/man/1-make/">make</a>(1)-like build utility for Ruby. Tasks and dependencies are specified in standard Ruby syntax.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-m</code>, <code>--multitask</code></dt> 
<dd>Treat all tasks as multitasks.</dd> 
<dt><code>-B</code>, <code>--build-all</code></dt> 
<dd>Build all prerequisites, including those which are up-to-date.</dd> 
<dt><code>-j</code>, <code>--jobs</code> <var>num_jobs</var></dt> 
<dd>Specifies the maximum number of tasks to execute in parallel (default is number of CPU cores + 4).</dd>
</dl> <h3>Modules</h3>
<dl> 
<dt><code>-I</code>, <code>--libdir</code> <var>libdir</var></dt> 
<dd>Include <var>libdir</var> in the search path for required modules.</dd> 
<dt><code>-r</code>, <code>--require</code> <var>module</var></dt> 
<dd>Require <var>module</var> before executing rakefile.</dd>
</dl> <h3>Rakefile location</h3>
<dl> 
<dt><code>-f</code>, <code>--rakefile</code> <var>filename</var></dt> 
<dd>Use <var>filename</var> as the rakefile to search for.</dd> 
<dt><code>-N</code>, <code>--no-search</code>, <code>--nosearch</code></dt> 
<dd>Do not search parent directories for the Rakefile.</dd> 
<dt><code>-G</code>, <code>--no-system</code>, <code>--nosystem</code></dt> 
<dd>Use standard project Rakefile search paths, ignore system wide rakefiles.</dd> 
<dt><code>-R</code>, <code>--rakelib</code> <var>rakelibdir</var>, <code>--rakelibdir</code> <var>rakelibdir</var></dt> 
<dd>Auto-import any .rake files in <var>rakelibdir</var> (default is ‘rakelib’)</dd> 
<dt><code>-g</code>, <code>--system</code></dt> 
<dd>Use system-wide (global) rakefiles (usually ~/.rake/*.rake).</dd>
</dl> <h3>Debugging</h3>
<dl> 
<dt><code>--backtrace</code>=<var>out</var></dt> 
<dd>Enable full backtrace. <var>out</var> can be <code>stderr</code> (default) or <code>stdout</code>.</dd> 
<dt><code>-t</code>, <code>--trace</code>=<var>out</var></dt> 
<dd>Turn on invoke/execute tracing, enable full backtrace. <var>out</var> can be <code>stderr</code> (default) or <code>stdout</code>.</dd> 
<dt><code>--suppress-backtrace</code> <var>pattern</var></dt> 
<dd>Suppress backtrace lines matching regexp <var>pattern</var>. Ignored if <code>--trace</code> is on.</dd> 
<dt><code>--rules</code></dt> 
<dd>Trace the rules resolution.</dd> 
<dt><code>-n</code>, <code>--dry-run</code></dt> 
<dd>Do a dry run without executing actions.</dd> 
<dt><code>-T</code>, <code>--tasks</code> [<var>pattern</var>]</dt> 
<dd>Display the tasks (matching optional <var>pattern</var>) with descriptions, then exit.</dd> 
<dt><code>-D</code>, <code>--describe</code> [<var>pattern</var>]</dt> 
<dd>Describe the tasks (matching optional <var>pattern</var>), then exit.</dd> 
<dt><code>-W</code>, <code>--where</code> [<var>pattern</var>]</dt> 
<dd>Describe the tasks (matching optional <var>pattern</var>), then exit.</dd> 
<dt><code>-P</code>, <code>--prereqs</code></dt> 
<dd>Display the tasks and dependencies, then exit.</dd> 
<dt><code>-e</code>, <code>--execute</code> <var>code</var></dt> 
<dd>Execute some Ruby code and exit.</dd> 
<dt><code>-p</code>, <code>--execute-print</code> <var>code</var></dt> 
<dd>Execute some Ruby code, print the result, then exit.</dd> 
<dt><code>-E</code>, <code>--execute-continue</code> <var>code</var></dt> 
<dd>Execute some Ruby code, then continue with normal task processing.</dd>
</dl> <h3>Information</h3>
<dl> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Log message to standard output.</dd> 
<dt><code>-q</code>, <code>--quiet</code></dt> 
<dd>Do not log messages to standard output.</dd> 
<dt><code>-s</code>, <code>--silent</code></dt> 
<dd>Like <code>--quiet</code>, but also suppresses the ‘in directory’ announcement.</dd> 
<dt><code>-X</code>, <code>--no-deprecation-warnings</code></dt> 
<dd>Disable the deprecation warnings.</dd> 
<dt><code>--comments</code></dt> 
<dd>Show commented tasks only</dd> 
<dt><code>-A</code>, <code>--all</code></dt> 
<dd>Show all tasks, even uncommented ones (in combination with <code>-T</code> or <code>-D</code>)</dd> 
<dt><code>--job-stats</code> [<var>level</var>]</dt> 
<dd>Display job statistics. If <var>level</var> is ‘history’, displays a complete job list.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Display the program version.</dd> 
<dt><code>-h</code>, <code>-H</code>, <code>--help</code></dt> 
<dd>Display a help message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The complete documentation for <code>rake</code> has been installed at /usr/share/doc/rake-doc/html/index.html. It is also available online at <a href="https://ruby.github.io/rake">https://ruby.github.io/rake</a>.</p> <h2>AUTHORS</h2>
<p><code>rake</code> was written by Jim Weirich &lt;<a href="mailto:jim@weirichhouse.org">jim@weirichhouse.org</a>&gt;.</p>
<p>This manual was created by Caitlin Matos &lt;<a href="mailto:caitlin.matos@zoho.com">caitlin.matos@zoho.com</a>&gt; for the Debian project (but may be used by others). It was inspired by the manual by Jani Monoses &lt;<a href="mailto:jani@iv.ro">jani@iv.ro</a>&gt; for the Ubuntu project.</p>
