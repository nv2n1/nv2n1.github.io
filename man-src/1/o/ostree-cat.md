---
title: "ostree-cat(1)"
name: "ostree-cat"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-cat/"
description: "ostree-cat – Display or concatenate contents of files"
---

<p>ostree-cat – Display or concatenate contents of files</p> <h2>SYNOPSIS</h2>
<pre><code>ostree cat {COMMIT} {PATH...}</code></pre><h2>DESCRIPTION</h2>
<p>This command functions much like the typical Unix &quot;cat&quot; command, in that it displays the contents of a file, or concatenates them given two or more files. However, this command requires the user to specify a commit - a checksum or refspec corresponding to a given build. If you use a refspec, OSTree will refer to the most recent commit, unless you specify a parent build using the carat (^) at the end of the refspec. It will then operate the command in that given commit.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree cat my-branch helloworld.txt</b></p>
 <pre>        Hello, world!</pre>
