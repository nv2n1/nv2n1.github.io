---
title: "hub-push(1)"
name: "hub-push"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-push/"
description: "hub-push – Push a git branch to each of the listed remotes."
---

<p>hub-push – Push a git branch to each of the listed remotes.</p> <h2>SYNOPSIS</h2>
<pre><code>hub push REMOTE[,REMOTE2...] [REF]</code></pre><h2>EXAMPLES</h2> <pre>$ hub push origin,staging,qa bert_timeout
&gt; git push origin bert_timeout
&gt; git push staging bert_timeout
&gt; git push qa bert_timeout
$ hub push origin
&gt; git push origin HEAD</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-push/">git-push</a>(1)</p>
