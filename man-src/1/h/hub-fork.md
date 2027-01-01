---
title: "hub-fork(1)"
name: "hub-fork"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-fork/"
description: "hub-fork – Fork the current repository on GitHub and add a git remote for it."
---

<p>hub-fork – Fork the current repository on GitHub and add a git remote for it.</p> <h2>SYNOPSIS</h2>
<pre><code>hub fork [--no-remote] [--remote-name REMOTE] [--org ORGANIZATION]</code></pre><h2>OPTIONS</h2>
<p>--no-remote</p>
<p>Skip adding a git remote for the fork.</p>
<p>--remote-name <i>REMOTE</i></p>
<p>Set the name for the new git remote.</p>
<p>--org <i>ORGANIZATION</i></p>
<p>Fork the repository within this organization.</p> <h2>EXAMPLES</h2> <pre>$ hub fork
[ repo forked on GitHub ]
&gt; git remote add -f USER git@github.com:USER/REPO.git
$ hub fork --org=ORGANIZATION
[ repo forked on GitHub into the ORGANIZATION organization]
&gt; git remote add -f ORGANIZATION git@github.com:ORGANIZATION/REPO.git</pre> <h2>SEE ALSO</h2>
<p>hub-clone(1), <a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
