---
title: "App::Pinto::Command::clean(3)"
name: "app-pinto-command-clean"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-clean/"
description: "App::Pinto::Command::clean – remove orphaned distribution archives"
---

<p>App::Pinto::Command::clean – remove orphaned distribution archives</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT clean</code></pre><h2>DESCRIPTION</h2>
<p>The database for Pinto is transactional, so failures and aborted commands do not change the indexes. However, the filesystem where distribution archives are physically stored is not transactional and may become cluttered with archives that are not in the database.</p>
<p>Normally, Pinto tries to clean up those orphaned archives. But in some cases it might not. Running this command will force their removal.</p>
<p>This command also runs some optimizations on the database. So if your repository seems to be running slowly, try running this command to see if performance improves.</p> <h2>COMMAND ARGUMENTS</h2>
<p>None.</p> <h2>COMMAND OPTIONS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
