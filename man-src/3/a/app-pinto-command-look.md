---
title: "App::Pinto::Command::look(3)"
name: "app-pinto-command-look"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-look/"
description: "App::Pinto::Command::look – unpack and explore distributions with your shell"
---

<p>App::Pinto::Command::look – unpack and explore distributions with your shell</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT look [OPTIONS] TARGET ...</code></pre><h2>DESCRIPTION</h2>
<p>Unpack one or more distributions and explore its contents with your shell. This is handy if you want to manually inspect a distribution before use. At present, this command only works with local repositories and distributions that are already in the repository.</p>
<p>At present, this command only works with local repositories.</p> <h2>COMMAND ARGUMENTS</h2>
<p>Arguments are the targets you wish to look at. Targets can be specified as packages or distributions, such as:</p>

<pre>  Some::Package
  Some::Other::Package
  AUTHOR/Some-Dist-1.2.tar.gz
  AUTHOR/Some-Other-Dist-1.3.zip
</pre>
<p>You can also pipe arguments to this command over STDIN. In that case, blank lines and lines that look like comments (i.e. starting with &quot;#&quot; or ';') will be ignored.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--stack=NAME</dt> 
 
<dt>-s NAME</dt> 
<dd>Resolve package targets against the stack with the given NAME. Defaults to the name of whichever stack is currently marked as the default stack. For distribution targets (i.e. those specified with a complete AUTHOR/filename) the &quot;--stack&quot; option has no effect.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;PINTO_SHELL&quot;</dt> 
<dd>Sets the path to the command Pinto will use for the interactive shell. If this is not set, Pinto defaults to either &quot;SHELL&quot; or &quot;COMSPEC&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
