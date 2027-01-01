---
title: "vitodo(1)"
name: "vitodo"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vitodo/"
description: "vitodo – Edit the configured todo.txt tasking file using vi"
---

<p>vitodo – Edit the configured todo.txt tasking file using vi</p> <h3>SYNOPSIS</h3>
<p>vitodo</p> <h3>DESCRIPTION</h3>
<p>This command opens the configured todo.txt tasking file using “vi”.</p>
<p>Hooks are provided that can be run before and after todo.txt file processing. Scripts run before processing are to be stored in <i>/etc/todo.txt-base/prehooks</i>. Scripts run after processing are stored in <i>/etc/todo.txt-base/posthooks</i>. All scripts are run with a single argument defining the location of the todo.txt tasking file.</p>
<p>The location of the todo.txt tasking file is determined by running “todo.txt --info”.</p> <h3>SEE ALSO</h3>
<p>todo.txt(1), tdt(1), todo.txt-base(8), edittodo(1), listtodo(1), cdtodo(1), backuptodo(1), justone(1)</p>
