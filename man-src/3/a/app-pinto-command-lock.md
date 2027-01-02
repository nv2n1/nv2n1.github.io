---
title: "App::Pinto::Command::lock(3)"
name: "app-pinto-command-lock"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-lock/"
description: "App::Pinto::Command::lock – mark a stack as read-only"
---

<p>App::Pinto::Command::lock – mark a stack as read-only</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT lock [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command locks a stack so that its packages cannot be changed. It is typically used with the copy command to effectively create a read-only &quot;tag&quot; of a stack.</p>
<p>To unlock a stack, use the unlock command.</p> <h2>COMMAND ARGUMENTS</h2>
<p>As an alternative to the &quot;--stack&quot; option, you can also specify the stack as an argument. So the following examples are equivalent:</p>

<pre>  pinto --root REPOSITORY_ROOT lock --stack dev
  pinto --root REPOSITORY_ROOT lock dev
</pre>
<p>A stack specified as an argument in this fashion will override any stack specified with the &quot;--stack&quot; option. If a stack is not specified by neither argument nor option, then it defaults to the stack that is currently marked as the default stack.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--stack NAME</dt> 
 
<dt>-s NAME</dt> 
<dd>Lock the stack with the given NAME. Defaults to the name of whichever stack is currently marked as the default stack. Use the stacks command to see the stacks in the repository.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
