---
title: "App::Pinto::Command::stacks(3)"
name: "app-pinto-command-stacks"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-stacks/"
description: "App::Pinto::Command::stacks – show available stacks"
---

<p>App::Pinto::Command::stacks – show available stacks</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT stacks [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command lists the names (and some other details) of all the stacks currently available in the repository.</p> <h2>COMMAND ARGUMENTS</h2>
<p>None.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--format=FORMAT_SPECIFICATION</dt> 
<dd>Format each record in the listing with &quot;printf&quot;-style placeholders. Valid placeholders are:  <pre>  Placeholder    Meaning
  -----------------------------------------------------------------------------
  %k             Stack name
  %e             Stack description
  %M             Stack default status                             (*) = default
  %L             Stack lock status                                (!) = locked
  %i             Stack head revision id prefix
  $I             Stack head revision id
  %g             Stack head revision message (full)
  %t             Stack head revision message title
  %b             Stack head revision message body
  %u             Stack head revision committed-on
  %j             Stack head revision committed-by
  %%             A literal '%'
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
