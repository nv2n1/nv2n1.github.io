---
title: "pxtree(1)"
name: "pxtree"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxtree/"
description: "pxtree – display running processes in a tree"
---

<p><code>pxtree</code> – display running processes in a tree</p> <h2>SYNOPSIS</h2>
<pre><code>pxtree [--debug] [SEARCH]</code></pre><h2>DESCRIPTION</h2>
<p><code>pxtree</code> lists all running processes in a tree.</p>
<p>Process names are followed by their PIDs in parentheses. If multiple processes have the same names, they will be coalesced into one entry marked with (3×) in bold, where <b>3</b> in this case is the number of duplicates.</p>
<p>The optional <code>SEARCH</code> parameter can be:</p>
<ul> <li>A PID (Process ID)</li> <li>A process name or part of one</li> <li>A user name</li>
</ul>
<p>Any search hits will be highlighted in bold. All parents and children of all search hits will always be listed.</p>
<p>With the <code>--debug</code> flag, extra log messages are sometimes printed after <code>pxtree</code> finishes.</p> <h2>PROCESS NAMING</h2>
<p><code>pxtree</code> tries to be helpful about naming processes, and avoid printing names of various VMs.</p>
<p>For example, if you do <b>java -jar foo.jar</b>, <code>pxtree</code> will show this process as <b>foo.jar</b> rather than <b>java</b>.</p> <h2>SEE ALSO</h2>
<p>px(1), <a href="/docs/linux/man/1-ptop/">ptop</a>(1)</p> <h2>HOMEPAGE</h2>
<p><code>pxtree</code> lives at http://github.com/walles/px</p>
