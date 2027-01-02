---
title: "App::Pinto::Command::new(3)"
name: "app-pinto-command-new"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-new/"
description: "App::Pinto::Command::new – create a new empty stack"
---

<p>App::Pinto::Command::new – create a new empty stack</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT new [OPTIONS] STACK</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a new empty stack.</p>
<p>See the copy command to create a new stack from another one, or the props command to change a stack's properties after it has been created.</p> <h2>COMMAND ARGUMENTS</h2>
<p>The required argument is the name of the stack you wish to create. Stack names must be alphanumeric plus hyphens and underscores, and are not case sensitive.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--default</dt> 
<dd>Also mark the new stack as the default stack.</dd> 
<dt>--description=TEXT</dt> 
 
<dt>-d TEXT</dt> 
<dd>Use TEXT for the description of the stack.</dd> 
<dt>--target-perl-version=VERSION</dt> 
 
<dt>--tpv=VERSION</dt> 
<dd>Sets the target perl version for the stack. Pinto never pulls distributions for prerequisites that are satisfied by the core of the target perl version. VERSION must be a valid version number for an existing release of perl 5. Defaults to the global target Perl version of this repository.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
