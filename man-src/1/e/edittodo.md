---
title: "edittodo(1)"
name: "edittodo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edittodo/"
description: "edittodo – Edit the configured todo.txt tasking file using the default editor"
---

<p>edittodo – Edit the configured todo.txt tasking file using the default editor</p> <h3>SYNOPSIS</h3>
<p>edittodo</p> <h3>DESCRIPTION</h3>
<p>This command opens the configured todo.txt tasking file using the default editor.</p>
<p>Hooks are provided that can be run before and after todo.txt file processing. Scripts run before processing are to be stored in <i>/etc/todo.txt-base/prehooks</i>. Scripts run after processing are stored in <i>/etc/todo.txt-base/posthooks</i>. All scripts are run with a single argument defining the location of the todo.txt tasking file.</p>
<p>The location of the todo.txt tasking file is determined by running “todo.txt --info”.</p> <h3>SEE ALSO</h3>
<p>todo.txt(1), tdt(1), todo.txt-base(8), vitodo(1), listtodo(1), edittodo(1), cdtodo(1), backuptodo(1), justone(1)</p>
