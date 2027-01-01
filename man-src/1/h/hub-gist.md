---
title: "hub-gist(1)"
name: "hub-gist"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-gist/"
description: "hub-gist – Create and print GitHub Gists"
---

<p>hub-gist – Create and print GitHub Gists</p> <h2>SYNOPSIS</h2>
<pre><code>hub gist create [-oc] [--public] [FILES...]
hub gist show ID [FILENAME]</code></pre><h2>COMMANDS</h2>
<p><i>create</i></p>
<p>Create a new gist. If no <i>FILES</i> are specified, the content is read from standard input.</p>
<p><i>show</i></p>
<p>Print the contents of a gist. If the gist contains multiple files, the operation will error out unless <i>FILENAME</i> is specified.</p> <h2>OPTIONS</h2>
<p>--public</p>
<p>Make the new gist public (default: false).</p>
<p>-o, --browse</p>
<p>Open the new gist in a web browser.</p>
<p>-c, --copy</p>
<p>Put the URL of the new gist to clipboard instead of printing it.</p> <h2>EXAMPLES</h2> <pre>$ echo hello | hub gist create --public
$ hub gist create file1.txt file2.txt
# print a specific file within a gist:
$ hub gist show ID testfile1.txt</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-hub/">hub</a>(1), hub-api(1)</p>
