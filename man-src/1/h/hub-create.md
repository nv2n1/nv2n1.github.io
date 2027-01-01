---
title: "hub-create(1)"
name: "hub-create"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-create/"
description: "hub-create – Create a new repository on GitHub and add a git remote for it."
---

<p>hub-create – Create a new repository on GitHub and add a git remote for it.</p> <h2>SYNOPSIS</h2>
<pre><code>hub create [-poc] [-d DESCRIPTION] [-h HOMEPAGE] [[ORGANIZATION/]NAME]</code></pre><h2>OPTIONS</h2>
<p>-p, --private</p>
<p>Create a private repository.</p>
<p>-d, --description <i>DESCRIPTION</i></p>
<p>A short description of the GitHub repository.</p>
<p>-h, --homepage <i>HOMEPAGE</i></p>
<p>A URL with more information about the repository. Use this, for example, if your project has an external website.</p>
<p>--remote-name <i>REMOTE</i></p>
<p>Set the name for the new git remote (default: &quot;origin&quot;).</p>
<p>-o, --browse</p>
<p>Open the new repository in a web browser.</p>
<p>-c, --copy</p>
<p>Put the URL of the new repository to clipboard instead of printing it.</p>
<p>[<i>ORGANIZATION</i>/]<i>NAME</i></p>
<p>The name for the repository on GitHub (default: name of the current working directory).</p><p>Optionally, create the repository within <i>ORGANIZATION</i>.</p> <h2>EXAMPLES</h2> <pre>$ hub create
[ repo created on GitHub ]
&gt; git remote add -f origin git@github.com:USER/REPO.git
$ hub create sinatra/recipes
[ repo created in GitHub organization ]
&gt; git remote add -f origin git@github.com:sinatra/recipes.git</pre> <h2>SEE ALSO</h2>
<p>hub-init(1), <a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
