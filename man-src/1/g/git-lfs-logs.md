---
title: "git-lfs-logs(1)"
name: "git-lfs-logs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-logs/"
description: "git-lfs-logs – Show errors from the git-lfs command"
---

<p>git-lfs-logs – Show errors from the git-lfs command</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs logs
git lfs logs &lt;file&gt;
git lfs logs clear
git lfs logs boomtown</code></pre><h2>DESCRIPTION</h2>
<p>Display errors from the git-lfs command. Any time it crashes, the details are saved to &quot;.git/lfs/logs&quot;.</p> <h2>COMMANDS</h2>
<p>clear</p>
<p>Clears all of the existing logged errors.</p>
<p>boomtown</p>
<p>Triggers a dummy exception.</p> <h2>OPTIONS</h2>
<p>Without any options, git lfs logs simply shows the list of error logs.</p>
<p>&lt;file&gt;</p>
<p>Shows the specified error log. Use &quot;last&quot; to show the most recent error.</p> <h2>SEE ALSO</h2>
<p>Part of the git-lfs(1) suite.</p>
