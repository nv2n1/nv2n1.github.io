---
title: "git-magic(1)"
name: "git-magic"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-magic/"
description: "git-magic – Automate add/commit/push routines"
---

<p><b>git-magic</b> - Automate add/commit/push routines</p> <h2>SYNOPSIS</h2>
<pre><code>git-magic [-a] [-m msg] [-e] [-p] [-f]</code></pre><h2>DESCRIPTION</h2>
<p>Produces summary of changes for commit message from <b>git status --porcelain</b> output. Commits staged changes with the generated commit message and opens editor to modify generated commit message optionally. Also staging and pushing can be automated optionally.</p> <h2>OPTIONS</h2>
<p>-a</p>
<p>Adds everything including untracked files.</p>
<p>-m <i>msg</i></p>
<p>Use the given <i>msg</i> as the commit message. If multiple -m options are given, their values are concatenated as separate paragraphs. Passed to git commit command. The generated is appended to user-given messages.</p>
<p>-e</p>
<p>This option lets you further edit the generated message. Passed to git commit command.</p>
<p>-p</p>
<p>Runs <b>git push</b> after commit.</p>
<p>-f</p>
<p>Adds <b>--force-with-lease</b> option to <b>git push</b> command for safer force pushing.</p>
<p>-h</p>
<p>Prints synopsis.</p> <h2>EXAMPLES</h2>
<p>This example stages all changes then commits with automatic commit message.</p>
<dl> 
 
<dd> <pre>$ git magic -a
[feature/magic dc2a11e] A  man/git-magic.md
 1 file changed, 37 insertions(+)
 create mode 100644 man/git-auto.md
# git log
Author: overengineer &lt;54alpersaid@gmail.com&gt;
Date:   Thu Sep 30 20:14:22 2021 +0300
    M  man/git-magic.md</pre> </dd> 
 

</dl>
<p><b>-m</b> option PREPENDS generated message.</p>
<dl> 
 
<dd> <pre>$ git magic -am &quot;Added documentation for git magic&quot;
[feature/magic dc2a11e] Added documentation for git magic
 1 file changed, 42 insertions(+), 0 deletions(-)
 create mode 100644 A man/git-auto.md
$ git log
Author: overengineer &lt;54alpersaid@gmail.com&gt;
Date:   Thu Sep 30 20:14:22 2021 +0300
    Added documentation for git magic
    M  man/git-magic.md</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Alper S. Soylu <i>54alpersaid@gmail.com</i></p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
