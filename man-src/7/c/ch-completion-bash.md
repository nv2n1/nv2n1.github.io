---
title: "ch-completion.bash(7)"
name: "ch-completion-bash"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ch-completion-bash/"
description: "ch-completion.bash – Tab completion for the Charliecloud command line"
---

<p>ch-completion.bash – Tab completion for the Charliecloud command line</p> <h2>SYNOPSIS</h2>
<pre><code>$ source ch-completion.bash</code></pre><h2>DESCRIPTION</h2>
<p><b>ch-completion.bash</b> provides tab completion for the charliecloud command line. Currently, tab completion is available for Bash users for the executables <b>ch-image</b>, <b>ch-run</b>, and <b>ch-convert</b>.</p>
<p>We do not currently install the file if Charliecloud is built from source (see issue #1842 &lt;https://github.com/hpc/charliecloud/issues/1842&gt;). In this case, source it from the Charliecloud source code:</p> 
<pre>$ source $CHARLIECLOUD_SOURCE_PATH/bin/ch-completion.bash
</pre>
<p>If you installed with a distribution package, the procedure is probably nicer. See your distro’s docs if you installed a package.)</p>
<p>Disable completion with the utility function <b>ch-completion</b> added to your environment when the above is sourced:</p> 
<pre>$ ch-completion --disable
</pre>
<h2>DEPENDENCIES</h2>
<p>Tab completion has these additional dependencies:</p> <ul> <li>Bash ≥ 4.3.0</li> <li><b>bash-completion</b> library (GitHub &lt;https://github.com/scop/bash-completion&gt;, or it probably comes with your distribution, e.g. &lt;https://packages.debian.org/bullseye/bash-completion&gt;)</li>
</ul><h2>CH-COMPLETION</h2>
<p>Utility function for <b>ch-completion.bash</b>.</p> <h3>Synopsis</h3> 
<pre>$ ch-completion [ OPTIONS ]
</pre>
<h3>Description</h3>
<p><b>ch-completion</b> is a function to manage Charliecloud’s tab completion. It is added to the environment when completion is sourced. The option(s) given specify what to do:</p> <dl> 
<dt><b><b>--disable</b></b></dt> 
<dd>Disable tab completion for all Charliecloud executables.</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>Print help message.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version of tab completion that’s currently enabled.</dd> 
<dt><b><b>--version-ok</b></b></dt> 
<dd>Verify that tab completion version is consistent with that of <b>ch-image</b>.</dd>
</dl><h2>DEBUGGING</h2>
<p>Tab completion can write debugging logs to <b>/tmp/ch-completion.log</b>. Enable this by setting the environment variable <b>CH_COMPLETION_DEBUG</b>. (This is primarily intended for developers.)</p> <h2>Copyright</h2>
<p>contributors to the Charliecloud project, which has been established as “Charliecloud a Series of LF Projects, LLC”. For web site terms of use, trademark policy, and related information, please see: https://lfprojects.org.</p>
