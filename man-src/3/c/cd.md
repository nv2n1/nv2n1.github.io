---
title: "cd(3)"
name: "cd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cd/"
description: "cd – Change working directory"
---

<p>cd – Change working directory</p> <h2>SYNOPSIS</h2>
<p>cd ?dirName?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Change the current working directory to <i>dirName</i>, or to the home directory (as specified in the HOME environment variable) if <i>dirName</i> is not given. Returns an empty string. Note that the current working directory is a per-process resource; the <b>cd</b> command changes the working directory for all interpreters and (in a threaded environment) all threads.</p> <h2>EXAMPLES</h2>
<p>Change to the home directory of the user <b>fred</b>:</p>
 <pre><b>cd</b> ~fred</pre> <p>Change to the directory <b>lib</b> that is a sibling directory of the current one:</p>
 <pre><b>cd</b> ../lib</pre> <h2>SEE ALSO</h2>
<p>filename(3tcl), glob(3tcl), pwd(3tcl)</p> <h2>KEYWORDS</h2>
<p>working directory</p>
