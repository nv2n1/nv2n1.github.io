---
title: "App::Pinto::Command::default(3)"
name: "app-pinto-command-default"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-default/"
description: "App::Pinto::Command::default – mark the default stack"
---

<p>App::Pinto::Command::default – mark the default stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT default [OPTIONS] [STACK]</code></pre><h2>DESCRIPTION</h2>
<p>This command marks the given &quot;STACK&quot; as the default stack for the repository. The existing default stack (if one exists) is thereby unmarked. The default stack is used by most pinto commands where a stack is not explicitly specified either by option or argument.</p>
<p>If the &quot;--none&quot; option is given instead of a &quot;STACK&quot; argument, then the default stack is unmarked (if one exists). When a repository has no default stack, you will have to explicitly specify the stack as option or argument for most pinto commands.</p>
<p>Use the stacks command to list the stacks that currently exist in the repository and show which one is the default.</p> <h2>BEWARE</h2>
<p>Think carefully before changing the default stack. This will dramatically affect all users of the repository, so it is wise to notify them well in advance.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The argument is the name of the stack you wish to mark as the default. The stack must already exist. A stack argument cannot be used when the &quot;--none&quot; option is specified.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--none</dt> 
<dd>Unmarks the default stack (if one exists). This option cannot be used when the &quot;STACK&quot; argument is specified.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
