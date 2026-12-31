---

title: "stg-reset(1)"
name: "stg-reset"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-reset/"
description: "stg-reset – Reset the patch stack to an earlier state"
---

<p>stg-reset – Reset the patch stack to an earlier state</p> <h2>SYNOPSIS</h2>
<pre><code>stg reset [--hard] [&lt;committish&gt; [&lt;patchname&gt;...]]
stg reset --hard</code></pre><h2>DESCRIPTION</h2>
<p>Reset the patch stack to an earlier state. If no state is specified, reset only the changes in the worktree.</p>
<p>The state is specified with a commit id from the stack log, which may be viewed with <b><a href="/docs/linux/man/1-stg-log/">stg-log</a></b>(1). Patch name arguments may optionally be provided to limit which patches are reset.</p> <h2>OPTIONS</h2>
<p>--hard</p>
<p>Discard changes in the index and worktree</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
