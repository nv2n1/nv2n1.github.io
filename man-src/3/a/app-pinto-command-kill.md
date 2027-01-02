---
title: "App::Pinto::Command::kill(3)"
name: "app-pinto-command-kill"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-kill/"
description: "App::Pinto::Command::kill – permanently delete a stack"
---

<p>App::Pinto::Command::kill – permanently delete a stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT kill [OPTIONS] STACK</code></pre><h2>DESCRIPTION</h2>
<p>This command permanently deletes a stack. Once a stack is killed, there is no direct way to get it back. However, any distributions that were registered on the stack will still remain in the repository.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The required argument is the name of the stack you wish to kill. Stack names must be alphanumeric plus hyphens and underscores, and are not case-sensitive.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--force</dt> 
<dd>Kill the stack even if it is currently locked. Normally, locked stacks cannot be deleted. Take care when deleting a locked stack as it usually means the stack is important to someone.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
