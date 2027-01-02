---
title: "App::Pinto::Command::init(3)"
name: "app-pinto-command-init"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-init/"
description: "App::Pinto::Command::init – create a new repository"
---

<p>App::Pinto::Command::init – create a new repository</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT init [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a new repository. If the target directory does not exist, it will be created for you. If it does already exist, then it must be empty. You can set the configuration properties of the new repository using the command line options listed below.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The path to the repository root directory can also be be given as an argument, which will silently override the &quot;--root&quot; option. So the following are equivalent:</p>

<pre>  pinto --root=/some/directory init
  pinto init /some/directory
</pre> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--description=TEXT</dt> 
<dd>A brief description of the initial stack. Defaults to &quot;the initial stack&quot;. This option is only allowed if the &quot;STACK&quot; argument is given.</dd> 
<dt>--no-default</dt> 
<dd>Do not mark the initial stack as the default stack. If you choose not to mark the default stack, then you'll be required to specify the &quot;--stack&quot; option for most commands. You can always mark (or unmark) the default stack at any time by using the default command.</dd> 
<dt>--recurse</dt> 
 
<dt>--no-recurse</dt> 
<dd>Sets the default recursion behavior for the pull add add commands. &quot;--recurse&quot; means that commands will be recursive by default. &quot;--no-recurse&quot; means commands will not be recursive. If you do not specify either of these, it defaults to being recursive. However, each command can always override this default.</dd> 
<dt>--source=URI</dt> 
<dd>The URI of the upstream repository where distributions will be pulled from. This is usually the URI of a CPAN mirror, and it defaults to &lt;http://cpan.perl.org&gt; and &lt;http://backpan.perl.org&gt;. But it could also be a CPAN::Mini mirror, or another Pinto repository. <p>You can specify multiple repository URIs by repeating the &quot;--source&quot; option. Repositories that appear earlier in the list have priority over those that appear later. See Pinto::Manual for more information about using multiple upstream repositories.</p> </dd> 
<dt>--stack=NAME</dt> 
<dd>Sets the name of the initial stack. Stack names must be alphanumeric plus hyphens, underscores, and periods, and are not case-sensitive. Defaults to &quot;master&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
