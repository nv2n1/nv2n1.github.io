---
title: "git-annex-benchmark(1)"
name: "git-annex-benchmark"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-benchmark/"
description: "git-annex-benchmark – benchmark git-annex commands"
---

<p>git-annex-benchmark – benchmark git-annex commands</p> <h2>SYNOPSIS</h2>
<pre><code>git annex benchmark [criterionopts] ( -- commmand [; command] | --databases=N )</code></pre><h2>DESCRIPTION</h2>
<p>When git-annex is built with benchmarking support, this command can be used to benchmark any other git-annex command. For example &quot;git annex benchmark -- get .&quot; will benchmark &quot;git annex get&quot;.</p>
<p>The command being benchmarked is run in the current git-annex repository. It does not run just once; the benchmarking process will run it several times to get a statistically meaningful result.</p>
<p>When benchmarking an action like &quot;git annex get&quot;, the first run will often do much more than subseqent runs. To make the benchmark repeat an action like getting a file each time, additional commands can be listed, separated by ';'. (Note that ';' needs to be escaped from the shell.) The combined script will be run repeatedly by the benchmark. An example of using this:</p>
<p> <br/> git annex benchmark -- get . ';' drop .</p>
<p>Note that git-annex benchmark does not fork new git-annex processes when benchmarking; it calls the command to benchmark internally, and so avoids git-annex's startup overhead. (So don't try to use it to optimise git-annex startup.)</p> <h2>OPTIONS</h2>
<p>Before the &quot;--&quot; any of the criterion library's command-line options can be used.</p>
<p>Any options that git-annex usually accepts can be included after the command to benchmark.</p>
<p>The --databases=N option benchmark's git-annex's use of sqlite databases, instead of a command. N is the number of items to benchmark.</p> <h2>OUTPUT</h2>
<p>The output of the commands being benchmarked goes to standard output and standard error as usual. It's often a good idea to use --quiet to avoid unnecessary output, unless the generation of that output is part of what you want to benchmark.</p>
<p>The benchmark report is output to standard output by default, although criterion options can be used to redirect it to a file. For example:</p>
<p> <br/> git annex benchmark -o bench -- find &gt;/dev/null</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
