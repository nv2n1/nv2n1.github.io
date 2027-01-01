---
title: "hub-clone(1)"
name: "hub-clone"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-clone/"
description: "hub-clone – Clone a repository from GitHub."
---

<p>hub-clone – Clone a repository from GitHub.</p> <h2>SYNOPSIS</h2>
<pre><code>hub clone [-p] [OPTIONS] [USER/]REPOSITORY [DESTINATION]</code></pre><h2>OPTIONS</h2>
<p>-p</p>
<p>(Deprecated) Clone private repositories over SSH.</p>
<p>[<i>USER</i>/]<i>REPOSITORY</i></p>
<p><i>USER</i> defaults to your own GitHub username.</p>
<p><i>DESTINATION</i></p>
<p>Directory name to clone into (default: <i>REPOSITORY</i>).</p> <h2>PROTOCOL USED FOR CLONING</h2>
<p>The <b>git:</b> protocol will be used for cloning public repositories, while the SSH protocol will be used for private repositories and those that you have push access to. Alternatively, hub can be configured to use HTTPS protocol for everything. See &quot;HTTPS instead of git protocol&quot; and &quot;HUB_PROTOCOL&quot; of <a href="/docs/linux/man/1-hub/">hub</a>(1).</p> <h2>EXAMPLES</h2> <pre>$ hub clone rtomayko/ronn
&gt; git clone git://github.com/rtomayko/ronn.git</pre> <h2>SEE ALSO</h2>
<p>hub-fork(1), <a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-clone/">git-clone</a>(1)</p>
