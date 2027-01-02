---
title: "App::Pinto::Command::log(3)"
name: "app-pinto-command-log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-log/"
description: "App::Pinto::Command::log – show the revision logs of a stack"
---

<p>App::Pinto::Command::log – show the revision logs of a stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT log [STACK] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>!! THIS COMMAND IS EXPERIMENTAL !!</p>
<p>This command shows the revision logs for the stack.</p> <h2>COMMAND ARGUMENTS</h2>
<p>As an alternative to the &quot;--stack&quot; option, you can specify it as an argument. So the following examples are equivalent:</p>

<pre>  pinto --root REPOSITORY_ROOT log --stack=dev
  pinto --root REPOSITORY_ROOT log dev
</pre>
<p>A &quot;stack&quot; argument will override anything specified with the &quot;--stack&quot; option. If the stack is not specified using neither argument nor option, then the logs of the default stack will be shown.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--with-diffs</dt> 
 
<dt>-d</dt> 
<dd>For each revision, also show the diff from the previous revision. If the &quot;PINTO_DETAILED_DIFF&quot; environment varaible is set to a true value, a detailed diff will be shown.</dd> 
<dt>--stack NAME</dt> 
 
<dt>-s NAME</dt> 
<dd>Show the logs of the stack with the given NAME. Defaults to the name of whichever stack is currently marked as the default stack. Use the stacks command to see the stacks in the repository.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
