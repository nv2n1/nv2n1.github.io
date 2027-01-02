---
title: "App::Pinto::Command::revert(3)"
name: "app-pinto-command-revert"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-revert/"
description: "App::Pinto::Command::revert – revert stack to a prior revision"
---

<p>App::Pinto::Command::revert – revert stack to a prior revision</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT revert [OPTIONS] [STACK] [REVISION]</code></pre><h2>DESCRIPTION</h2>
<p>!! THIS COMMAND IS EXPERIMENTAL !!</p>
<p>This command restores the head of the stack to a prior state by creating a new revision that matches the prior state. See the reset command to move the head back to a prior state and discard subsequent revisions.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The arguments are the name of the stack and/or the id of the revision to revert to. If the revision id is not specified, it defaults to the immediate parent of head revision of the stack. If the stack is not specified, then it defaults to whichever stack is currently marked as the default. The stack can also be specified using the &quot;--stack&quot; option. Some examples:</p>

<pre>  pinto ... revert                   # Revert default stack to previous revision
  pinto ... revert af01256e          # Revert default stack to revision af01256e
  pinto ... revert mystack af01256e  # Revert mystack to revision af0125e
</pre> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--dry-run</dt> 
<dd>Go through all the motions, but do not actually commit any changes to the repository. At the conclusion, a diff showing the changes that would have been made will be displayed. Use this option to see how upgrades would potentially impact the stack.</dd> 
<dt>--force</dt> 
<dd>Force reversion even if the revision is not actually an ancestor. Normally, you can only revert to a revision that the stack has actually been at. This option only has effect if you specify a target revision argument.</dd> 
<dt>--message=TEXT</dt> 
 
<dt>-m TEXT</dt> 
<dd>Use TEXT as the revision history log message. If you do not use the &quot;--message&quot; option or the &quot;--use-default-message&quot; option, then you will be prompted to enter the message via your text editor. Use the &quot;PINTO_EDITOR&quot; or &quot;EDITOR&quot; or &quot;VISUAL&quot; environment variables to control which editor is used. A log message is not required whenever the &quot;--dry-run&quot; option is set, or if the action did not yield any changes to the repository.</dd> 
<dt>--stack=NAME</dt> 
 
<dt>-s NAME</dt> 
<dd>Peform reversion on the stack with the given NAME. Defaults to the name of whichever stack is currently marked as the default stack. Use the stacks command to see the stacks in the repository. This option is silently ignored if the stack is specified as a command argument instead.</dd> 
<dt>--use-default-message</dt> 
 
<dt>-M</dt> 
<dd>Use the default value for the revision history log message. Pinto will generate a semi-informative log message just based on the command and its arguments. If you set an explicit message with &quot;--message&quot;, the &quot;--use- default-message&quot; option will be silently ignored.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
