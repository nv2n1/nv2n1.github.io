---
title: "magicsort(1)"
name: "magicsort"
section: "1"
letter: "m"
url: "/docs/linux/man/1-magicsort/"
description: "magicsort – Categorize files by their file(1) magic"
---

<p>magicsort – Categorize files by their <a href="/docs/linux/man/1-file/">file</a>(1) magic</p> <h2>SYNOPSIS</h2>
<pre><code>magicsort directory</code></pre><h2>DESCRIPTION</h2>
<p>Invokes the system's <b>file</b> utility on all files in <i>directory</i> non-recursively. For each different string that <b>file</b> outputs it will create a sub-directory of that name and move the file in there.</p> <h2>SEE ALSO</h2>
<p><b>magicrescue</b>(1), <b>dupemap</b>(1)</p> <h2>AUTHOR</h2>
<p>Jonas Jensen &lt;jbj@knef.dk&gt;</p> <h2>LATEST VERSION</h2>
<p>This tool is part of Magic Rescue. You can find the latest version at &lt;https://github.com/jbj/magicrescue&gt;</p>
