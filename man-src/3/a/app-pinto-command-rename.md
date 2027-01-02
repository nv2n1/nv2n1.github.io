---
title: "App::Pinto::Command::rename(3)"
name: "app-pinto-command-rename"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-rename/"
description: "App::Pinto::Command::rename – change the name of a stack"
---

<p>App::Pinto::Command::rename – change the name of a stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT rename [OPTIONS] STACK TO_STACK</code></pre><h2>DESCRIPTION</h2>
<p>This command changes the name of an existing stack. Once the name is changed, you will not be able to perform commands or access archives via the old stack name.</p>
<p>See the new command to create a new empty stack, or the copy command to duplicate an existing stack, or the props command to change a stack's properties after it has been created.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The two required arguments are the current name and new name of the stack. Stack names must be alphanumeric plus hyphens and underscores, and are not case-sensitive.</p> <h2>COMMAND OPTIONS</h2>
<p>NONE.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
