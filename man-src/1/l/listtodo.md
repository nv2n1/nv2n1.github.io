---
title: "listtodo(1)"
name: "listtodo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-listtodo/"
description: "listtodo – Create a context-based todo list from todo.txt task file"
---

<p>listtodo – Create a context-based todo list from todo.txt task file</p> <h3>SYNOPSIS</h3>
<p>listtodo [options]</p> <h3>DESCRIPTION</h3>
<p>This program creates a formatted context listing of the tasks in the configured todo.txt tasking file. The output is saved to a <i>.odt</i> file, and is automatically opened.</p>
<p>The default location of the todo.txt tasking file is determined by running “todo.txt --info”.</p> <h3>OPTIONS</h3>
<ul> <li><i>-h</i>, <i>--help</i> - Print help and exit</li> <li><i>-f &lt;FILE&gt;&gt;</i> - Use <i>&lt;FILE&gt;</i> as the tasking file</li> <li><i>-p &lt;PRIORITY&gt;</i> - Only show tasks with priority <i>&lt;PRIORITY&gt;</i> or higher</li> <li><i>-t</i> - Output the tasks to STDOUT</li>
</ul> <h3>SEE ALSO</h3>
<p>todo.txt(1), tdt(1), todo.txt-base(8), edittodo(1), vitodo(1), listtodo(1), cdtodo(1), backuptodo(1), justone(1)</p>
