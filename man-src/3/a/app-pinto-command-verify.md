---
title: "App::Pinto::Command::verify(3)"
name: "app-pinto-command-verify"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-verify/"
description: "App::Pinto::Command::verify – report archives that are missing"
---

<p>App::Pinto::Command::verify – report archives that are missing</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT verify</code></pre><h2>DESCRIPTION</h2>
<p>This command reports distributions that are defined in the repository database, but the archives are not actually present. This could occur when Pinto aborts unexpectedly due to an exception or you terminate a command prematurely.</p>
<p>At the moment, it isn't clear how to fix this situation. In a future release you might be able to replace the archive for the distribution. But for now, this command simply lets you know if something has gone wrong in your repository.</p> <h2>COMMAND ARGUMENTS</h2>
<p>None</p> <h2>COMMAND OPTIONS</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
