---
title: "git-browse(1)"
name: "git-browse"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-browse/"
description: "git-browse – View the web page for the current repository"
---

<p><b>git-browse</b> - View the web page for the current repository</p> <h2>SYNOPSIS</h2>
<pre><code>git-browse [REMOTE-NAME] [FILE-NAME] [LINE-1] [LINE-2]</code></pre><h2>DESCRIPTION</h2>
<p>Opens the current git repository website in your default web browser.</p> <h2>OPTIONS</h2>
<p>REMOTE-NAME</p>
<p>The name of the remote you wish to browse to. Defaults to the first remote if not specified.</p>
<p>FILE-NAME</p>
<p>The name of the file you wish to browse to.</p>
<p>LINE-1</p>
<p>The line number of the file you wish to browse to.</p>
<p>LINE-2</p>
<p>The line range (from LINE-1 to LINE-2) of the file you wish to browse to.</p> <h2>EXAMPLES</h2>
<p>$ git browse</p>
<p>$ git browse upstream</p>
<p>$ git browse upstream bin/git-browse</p>
<p>$ git browse upstream bin/git-browse 42</p>
<p>$ git browse upstream bin/git-browse 1 42</p> <h2>AUTHOR</h2>
<p>Written by Mark Pitman &lt;<i>https://github.com/mapitman</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
