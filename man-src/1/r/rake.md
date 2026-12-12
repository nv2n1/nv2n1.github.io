---

title: "rake(1)"
name: "rake"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rake/"
description: "rake – make-like build utility for Ruby"
---

<p>rake 11.2.2</p>

<p> <code>rake</code> &#8211; make-like build utility for Ruby </p>
<h2>SYNOPSIS</h2>
<p> <code>rake</code> [-<code>f </code><i>rakefile</i> ] [<i>options</i> ] <i>targets &#8230;</i></p>
<h2>DESCRIPTION</h2>
<p> <code>rake</code> is a <a href="/docs/linux/man/1-make/">make</a>(1)Ns-like build utility for Ruby. Tasks and dependencies are specified in standard Ruby syntax.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-m , --multitask</code></dt>
<dd> Treat all tasks as multitasks.</dd>
<dt><code>-B , --build-all</code></dt>
<dd> Build all prerequisites, including those which are up-to-date.</dd>
<dt><code>-j , --jobs </code><i>num_jobs</i></dt>
<dd> Specifies the maximum number of tasks to execute in parallel (default is number of CPU cores + 4).</dd></dl>
<h3>Modules</h3>
<dl>
<dt><code>-I , --libdir </code><i>libdir</i></dt>
<dd> Include <i>libdir</i> in the search path for required modules.</dd>
<dt><code>-r , --require </code><i>module</i></dt>
<dd> Require <i>module</i> before executing rakefile</dd></dl>
<h3>Rakefile location</h3>
<dl>
<dt><code>-f , --rakefile </code><i>filename</i></dt>
<dd> Use <i>filename</i> as the rakefile to search for.</dd>
<dt><code>-N , --no-search , --nosearch</code></dt>
<dd> Do not search parent directories for the Rakefile.</dd>
<dt><code>-G , --no-system , --nosystem</code></dt>
<dd> Use standard project Rakefile search paths, ignore system wide rakefiles.</dd>
<dt><code>-R , --rakelib </code><i>rakelibdir , &#8211;</i><code>-rakelibdir </code><i>rakelibdir</i></dt>
<dd> Auto-import any .rake files in <i>rakelibdir</i> (default is `rakelib&#8217;</dd>
<dt><code>-g , --system</code></dt>
<dd> Use system-wide (global) rakefiles (usually ~/.rake/*.rake )</dd></dl>
<h3>Debugging</h3>
<dl>
<dt><code>--backtrace = </code><i>out</i></dt>
<dd> Enable full backtrace. <i>out</i> can be <code>stderr</code> (default) or <code>stdout</code></dd>
<dt><code>-t , --trace = </code><i>out</i></dt>
<dd> Turn on invoke/execute tracing, enable full backtrace. <i>out</i> can be <code>stderr</code> (default) or <code>stdout</code></dd>
<dt><code>--suppress-backtrace </code><i>pattern</i></dt>
<dd> Suppress backtrace lines matching regexp <i>pattern</i> Ignored if &#8211;<code>-trace</code> is on.</dd>
<dt><code>--rules</code></dt>
<dd> Trace the rules resolution.</dd>
<dt><code>-n , --dry-run</code></dt>
<dd> Do a dry run without executing actions.</dd>
<dt><code>-T , --tasks </code>[<i>pattern</i> ]</dt>
<dd> Display the tasks (matching optional <i>pattern</i> with descriptions, then exit.</dd>
<dt><code>-D , --describe </code>[<i>pattern</i> ]</dt>
<dd> Describe the tasks (matching optional <i>pattern )</i> then exit.</dd>
<dt><code>-W , --where </code>[<i>pattern</i> ]</dt>
<dd> Describe the tasks (matching optional <i>pattern )</i> then exit.</dd>
<dt><code>-P , --prereqs</code></dt>
<dd> Display the tasks and dependencies, then exit.</dd>
<dt><code>-e , --execute </code><i>code</i></dt>
<dd> Execute some Ruby code and exit.</dd>
<dt><code>-p , --execute-print </code><i>code</i></dt>
<dd> Execute some Ruby code, print the result, then exit.</dd>
<dt><code>-E , --execute-continue </code><i>code</i></dt>
<dd> Execute some Ruby code, then continue with normal task processing.</dd></dl>
<h3>Information</h3>
<dl>
<dt><code>-v , --verbose</code></dt>
<dd> Log message to standard output.</dd>
<dt><code>-q , --quiet</code></dt>
<dd> Do not log messages to standard output.</dd>
<dt><code>-s , --silent</code></dt>
<dd> Like &#8211;<code>-quiet</code> but also suppresses the `in directory&#8217; announcement.</dd>
<dt><code>-X , --no-deprecation-warnings</code></dt>
<dd> Disable the deprecation warnings.</dd>
<dt><code>--comments</code></dt>
<dd> Show commented tasks only</dd>
<dt><code>-A , --all</code></dt>
<dd> Show all tasks, even uncommented ones (in combination with &#8211;<code>T</code> or &#8211;<code>D</code></dd>
<dt><code>--job-stats </code>[<i>level</i> ]</dt>
<dd> Display job statistics. If <i>level</i> is `history&#8217; displays a complete job list.</dd>
<dt><code>-V , --version</code></dt>
<dd> Display the program version.</dd>
<dt><code>-h , -H , --help</code></dt>
<dd> Display a help message.</dd></dl>
<h2>SEE ALSO</h2>
<p> The complete documentation for <code>rake</code> has been installed at /usr/share/doc/rake-doc/html/index.html It is also available online at Lk <a rel="nofollow" href="https://ruby.github.io/rake">https://ruby.github.io/rake</a> .</p>
<h2>AUTHORS</h2>
<p> An -nosplit <code>rake</code> was written by An Jim Weirich Aq Mt jim [at] weirichhouse.org . </p>
<p> This manual was created by An Caitlin Matos Aq Mt caitlin.matos [at] zoho.com for the Debian project (but may be used by others). It was inspired by the manual by An Jani Monoses Aq Mt jani [at] iv.ro for the Ubuntu project. </p>
