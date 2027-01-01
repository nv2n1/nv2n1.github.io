---
title: "hub-browse(1)"
name: "hub-browse"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-browse/"
description: "hub-browse – Open a GitHub repository in a web browser."
---

<p>hub-browse – Open a GitHub repository in a web browser.</p> <h2>SYNOPSIS</h2>
<pre><code>hub browse [-uc] [[USER/]REPOSITORY|--] [SUBPAGE]</code></pre><h2>OPTIONS</h2>
<p>-u, --url</p>
<p>Print the URL instead of opening it.</p>
<p>-c, --copy</p>
<p>Put the URL in clipboard instead of opening it.</p>
<p>[<i>USER</i>/]<i>REPOSITORY</i></p>
<p>Defaults to repository in the current working directory.</p>
<p><i>SUBPAGE</i></p>
<p>One of &quot;wiki&quot;, &quot;commits&quot;, &quot;issues&quot;, or other (default: &quot;tree&quot;).</p> <h2>EXAMPLES</h2> <pre>$ hub browse
&gt; open https://github.com/REPO
$ hub browse -- issues
&gt; open https://github.com/REPO/issues
$ hub browse jingweno/gh
&gt; open https://github.com/jingweno/gh
$ hub browse gh wiki
&gt; open https://github.com/USER/gh/wiki</pre> <h2>SEE ALSO</h2>
<p>hub-compare(1), <a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
