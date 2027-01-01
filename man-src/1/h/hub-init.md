---
title: "hub-init(1)"
name: "hub-init"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-init/"
description: "hub-init – Initialize a git repository and add a remote pointing to GitHub."
---

<p>hub-init – Initialize a git repository and add a remote pointing to GitHub.</p> <h2>SYNOPSIS</h2>
<pre><code>hub init -g</code></pre><h2>OPTIONS</h2>
<p>-g</p>
<p>After initializing the repository locally, add the &quot;origin&quot; remote pointing to &quot;<i>USER</i>/<i>REPO</i>&quot; repository on GitHub.</p><p><i>USER</i> is your GitHub username, while <i>REPO</i> is the name of the current working directory.</p> <h2>EXAMPLES</h2> <pre>$ hub init -g
&gt; git init
&gt; git remote add origin git@github.com:USER/REPO.git</pre> <h2>SEE ALSO</h2>
<p>hub-create(1), <a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-init/">git-init</a>(1)</p>
