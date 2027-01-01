---
title: "todo.txt-base(8)"
name: "todo-txt-base"
section: "8"
letter: "t"
url: "/docs/linux/man/8-todo-txt-base/"
description: "todo.txt-base – Extension support for todo.txt packages"
---

<p>todo.txt-base – Extension support for todo.txt packages</p> <h3>SYNOPSIS</h3>
<p>todo.txt-base {pre|post} &lt;taskfile&gt;</p> <h3>DESCRIPTION</h3>
<p>This command adds extension hook support to <i>todo.txt</i> applications.</p>
<p>With the <i>pre</i> argument, scripts found in the <i>/etc/todo.txt-base/prehooks/</i> directory are run. With the <i>post</i> argument, scripts found in the <i>/etc/todo.txt-base/posthooks/</i> directory are run. Scripts are run in alphabetical order. Each script is given a single argument with the full path to the todo.txt tasking file.</p> <h3>SEE ALSO</h3>
<p><a href="/docs/linux/man/1-vitodo/">vitodo</a>(1), <a href="/docs/linux/man/1-edittodo/">edittodo</a>(1), <a href="/docs/linux/man/1-listtodo/">listtodo</a>(1), <a href="/docs/linux/man/1-todo-txt/">todo.txt</a>(1), <a href="/docs/linux/man/1-tdt/">tdt</a>(1), <a href="/docs/linux/man/1-cdtodo/">cdtodo</a>(1), <a href="/docs/linux/man/1-backuptodo/">backuptodo</a>(1), <a href="/docs/linux/man/1-justone/">justone</a>(1)</p>
