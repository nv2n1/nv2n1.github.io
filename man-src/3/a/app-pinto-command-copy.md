---
title: "App::Pinto::Command::copy(3)"
name: "app-pinto-command-copy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-copy/"
description: "App::Pinto::Command::copy – create a new stack by copying another"
---

<p>App::Pinto::Command::copy – create a new stack by copying another</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT copy [OPTIONS] STACK TO_STACK</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a new stack by copying an existing one. All the pins and properties from the existing stack will also be copied to the new one. The new stack must not already exist.</p>
<p>Use the new command to create a new empty stack, or the props command to change a stack's properties after it has been created.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The two required arguments are the name of the source and target stacks. Stack names must be alphanumeric plus hyphens, underscores, and periods, and are not case-sensitive.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--default</dt> 
<dd>Also mark the new stack as the default stack.</dd> 
<dt>--description=TEXT</dt> 
 
<dt>-d TEXT</dt> 
<dd>Use TEXT for the description of the stack. If not specified, defaults to 'Copy of stack STACK'.</dd> 
<dt>--lock</dt> 
<dd>Also lock the new stack to prevent future changes. This is useful for creating a read-only &quot;tag&quot; of a stack. You can always use the lock or unlock commands at a later time.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
