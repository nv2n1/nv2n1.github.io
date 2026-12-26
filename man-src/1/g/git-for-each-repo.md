---

title: "git-for-each-repo(1)"
name: "git-for-each-repo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-for-each-repo/"
description: "git-for-each-repo – Run a Git command on a list of repositories"
---

<p>git-for-each-repo – Run a Git command on a list of repositories</p> <h2>SYNOPSIS</h2>
<pre><code>git for-each-repo --config=&lt;config&gt; [--] &lt;arguments&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Run a Git command on a list of repositories. The arguments after the known options or <b>--</b> indicator are used as the arguments for the Git subprocess.</p>
<p>THIS COMMAND IS EXPERIMENTAL. THE BEHAVIOR MAY CHANGE.</p>
<p>For example, we could run maintenance on each of a list of repositories stored in a <b>maintenance.repo</b> config variable using</p>
 <pre>git for-each-repo --config=maintenance.repo maintenance run</pre> 
<p>This will run <b>git</b> <b>-C</b> <i>&lt;repo&gt;</i> <b>maintenance</b> <b>run</b> for each value <i>&lt;repo&gt;</i> in the multi-valued config variable <b>maintenance.repo</b>.</p> <h2>OPTIONS</h2>
<p>--config=&lt;config&gt;</p>
<p>Use the given config variable as a multi-valued list storing absolute path names. Iterate on that list of paths to run the given arguments.</p><p>These config values are loaded from system, global, and local Git config, as available. If <b>git</b> <b>for-each-repo</b> is run in a directory that is not a Git repository, then only the system and global config is used.</p> <p>--keep-going</p>
<p>Continue with the remaining repositories if the command failed on a repository. The exit code will still indicate that the overall operation was not successful.</p><p>Note that the exact exit code of the failing command is not passed through as the exit code of the <b>for-each-repo</b> command: If the command failed in any of the specified repositories, the overall exit code will be 1.</p> <h2>SUBPROCESS BEHAVIOR</h2>
<p>If any <b>git</b> <b>-C</b> <i>&lt;repo&gt;</i> <i>&lt;arguments&gt;</i> subprocess returns a non-zero exit code, then the <b>git</b> <b>for-each-repo</b> process returns that exit code without running more subprocesses.</p>
<p>Each <b>git</b> <b>-C</b> <i>&lt;repo&gt;</i> <i>&lt;arguments&gt;</i> subprocess inherits the standard file descriptors <b>stdin</b>, <b>stdout</b>, and <b>stderr</b>.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
