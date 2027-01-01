---
title: "counttodo(1)"
name: "counttodo"
section: "1"
letter: "c"
url: "/docs/linux/man/1-counttodo/"
description: "counttodo – Return a count of the active tasks in a todo.txt file"
---

<p>counttodo – Return a count of the active tasks in a todo.txt file</p> <h3>SYNOPSIS</h3>
<p>counttodo [-f FILE]</p> <h3>DESCRIPTION</h3>
<p>Count the number of active tasks in a todo.txt file.</p>
<p>Empty or whitespace-only lines are excluded from the count.</p>
<p>Lines which have no context flag (@foo) are excluded.</p>
<p>Lines containing pending context flags (@~foo) are excluded. Comment lines, starting with a “#”, are excluded.</p> <h3>OPTIONS</h3>
<ul> <li><i>-h</i>, <i>–help</i> - Print help and exit</li> <li><i>-f</i>, <i>–file</i> – Specify the todo.txt file location (Default via todo.txt --info)</li>
</ul> <h3>SEE ALSO</h3>
<p>todo.txt-base(8), todo.txt(8), gtdcleanup(1)</p>
