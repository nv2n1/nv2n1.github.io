---
title: "App::Pinto::Command::merge(3)"
name: "app-pinto-command-merge"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-merge/"
description: "App::Pinto::Command::merge – join two stack histories together"
---

<p>App::Pinto::Command::merge – join two stack histories together</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT merge [OPTIONS] STACK [INTO_STACK]</code></pre><h2>DESCRIPTION</h2>
<p>!! THIS COMMAND IS EXPERIMENTAL !!</p>
<p>This command joins the history of one stack with another. At present, it is only capable of doing a &quot;fast-forward&quot; merge when the head of STACK is a direct descendant of the head of INTO_STACK.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The first mandatory argument is the name of the stack to merge from. The second optional argument is the name of the stack to merge to. If the second argument is not specified, it defaults to whichever stack is currently marked as the default. Here are some examples:</p>

<pre>  pinto ... merge dev               # Merge the &quot;dev&quot; stack into the default stack
  pinto ... merge dev prod          # Merge the &quot;dev&quot; stack into the &quot;prod&quot; stack
</pre> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--dry-run</dt> 
<dd>Go through all the motions, but do not actually commit any changes to the repository. At the conclusion, a diff showing the changes that would have been made will be displayed. Use this option to see how upgrades would potentially impact the stack.</dd> 
<dt>--message=TEXT</dt> 
 
<dt>-m TEXT</dt> 
<dd>Use TEXT as the revision history log message. If you do not use the &quot;--message&quot; option or the &quot;--use-default-message&quot; option, then you will be prompted to enter the message via your text editor. Use the &quot;PINTO_EDITOR&quot; or &quot;EDITOR&quot; or &quot;VISUAL&quot; environment variables to control which editor is used. A log message is not required whenever the &quot;--dry-run&quot; option is set, or if the action did not yield any changes to the repository.</dd> 
<dt>--use-default-message</dt> 
 
<dt>-M</dt> 
<dd>Use the default value for the revision history log message. Pinto will generate a semi-informative log message just based on the command and its arguments. If you set an explicit message with &quot;--message&quot;, the &quot;--use- default-message&quot; option will be silently ignored.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
