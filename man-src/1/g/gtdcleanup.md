---
title: "gtdcleanup(1)"
name: "gtdcleanup"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtdcleanup/"
description: "gtdcleanup – Perform a GTD-style cleanup of a todo.txt task file"
---

<p>gtdcleanup – Perform a GTD-style cleanup of a todo.txt task file</p> <h3>SYNOPSIS</h3>
<p>gtdcleanup [-h] &lt;path&gt;</p> <h3>DESCRIPTION</h3>
<p>This program will process a task file that is formatted according to the todo.txt specification, and group all tasks according to project.</p>
<p>Each project is given a project header.</p>
<p>Tasks in an existing project section are given a “+” project tag, if they do not already have one.</p>
<p>Tasks with a project tag that does not match the current project section are moved to the appropriate project section.</p>
<p>There is a special “_None” project section for tasks for which a project cannot be identified.</p>
<p>This is designed to be installable as a todo.txt-base pre or post hook.</p> <h3>ARGUMENTS</h3>
<dl> 
<dt>•</dt> 
<dd><i>&lt;path&gt;</i> - the path to the todo.txt file</dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt>•</dt> 
<dd><i>-h</i>, <i>–help</i> - Print help and exit</dd>
</dl> <h3>SEE ALSO</h3>
<p>todo.txt-base(8), edittodo(8), vitodo(8), todo.txt(8), <a href="/docs/linux/man/1-project/">project</a>(1), counttodo(1)</p>
