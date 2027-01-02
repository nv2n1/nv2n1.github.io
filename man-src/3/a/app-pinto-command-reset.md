---
title: "App::Pinto::Command::reset(3)"
name: "app-pinto-command-reset"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-reset/"
description: "App::Pinto::Command::reset – reset stack to a prior revision"
---

<p>App::Pinto::Command::reset – reset stack to a prior revision</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT reset [OPTIONS] REVISION</code></pre><h2>DESCRIPTION</h2>
<p>!! THIS COMMAND IS EXPERIMENTAL !!</p>
<p>This command moves the head of the stack to a prior revision, thereby discarding subsequent revisions. See the revert command to restore the stack to a prior revision by creating a new revision.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The arguments are the name of the stack and the id of the revision to reset to. If the stack is not specified, then it defaults to whichever stack is currently marked as the default. The stack can also be specified using the &quot;--stack&quot; option. Some examples:</p>

<pre>  pinto ... reset af01256e          # Reset default stack to revision af01256e
  pinto ... reset mystack af01256e  # Reset mystack to revision af0125e
</pre> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--force</dt> 
<dd>Force reset even if the revision is not actually an ancestor. Normally, you can only reset to a revision that the stack has actually been at.</dd> 
<dt>--stack=NAME</dt> 
 
<dt>-s NAME</dt> 
<dd>Peform reset on the stack with the given NAME. Defaults to the name of whichever stack is currently marked as the default stack. Use the stacks command to see the stacks in the repository. This option is silently ignored if the stack is specified as a command argument instead.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
