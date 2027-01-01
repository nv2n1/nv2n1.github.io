---
title: "hub-remote(1)"
name: "hub-remote"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-remote/"
description: "hub-remote – Add a git remote for a GitHub repository."
---

<p>hub-remote – Add a git remote for a GitHub repository.</p> <h2>SYNOPSIS</h2>
<pre><code>hub remote add [-p] [OPTIONS] USER[/REPOSITORY]
hub remote set-url [-p] [OPTIONS] NAME USER[/REPOSITORY]</code></pre><h2>OPTIONS</h2>
<p>-p</p>
<p>(Deprecated) Use the <b>ssh:</b> protocol instead of <b>git:</b> for the remote URL. The writeable <b>ssh:</b> protocol is automatically used for own repos, GitHub Enterprise remotes, and private or pushable repositories.</p>
<p><i>USER</i>[/<i>REPOSITORY</i>]</p>
<p>If <i>USER</i> is &quot;origin&quot;, that value will be substituted for your GitHub username. <i>REPOSITORY</i> defaults to the name of the current working directory.</p> <h2>EXAMPLES</h2> <pre>$ hub remote add jingweno
&gt; git remote add jingweno git://github.com/jingweno/REPO.git
$ hub remote add origin
&gt; git remote add origin git@github.com:USER/REPO.git</pre> <h2>SEE ALSO</h2>
<p>hub-fork(1), <a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-remote/">git-remote</a>(1)</p>
