---
title: "hub-delete(1)"
name: "hub-delete"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-delete/"
description: "hub-delete – Delete an existing repository on GitHub."
---

<p>hub-delete – Delete an existing repository on GitHub.</p> <h2>SYNOPSIS</h2>
<pre><code>hub delete [-y] [ORGANIZATION/]NAME</code></pre><h2>OPTIONS</h2>
<p>-y, --yes</p>
<p>Skip the confirmation prompt and immediately delete the repository.</p>
<p>[<i>ORGANIZATION</i>/]<i>NAME</i></p>
<p>The name for the repository on GitHub.</p> <h2>EXAMPLES</h2> <pre>$ hub delete recipes
[ personal repo deleted on GitHub ]
$ hub delete sinatra/recipes
[ repo deleted in GitHub organization ]</pre> <h2>SEE ALSO</h2>
<p>hub-init(1), <a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
