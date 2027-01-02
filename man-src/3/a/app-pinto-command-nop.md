---
title: "App::Pinto::Command::nop(3)"
name: "app-pinto-command-nop"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-nop/"
description: "App::Pinto::Command::nop – do nothing"
---

<p>App::Pinto::Command::nop – do nothing</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT nop [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command is a no-operation. It puts a shared lock on the repository, but does not perform any operations. This is really only used for diagnostic purposes. So don't worry about it too much.</p> <h2>COMMAND ARGUMENTS</h2>
<p>None.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--sleep N</dt> 
<dd>Sleep for N seconds before releasing the lock and exiting. Default is 0.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
