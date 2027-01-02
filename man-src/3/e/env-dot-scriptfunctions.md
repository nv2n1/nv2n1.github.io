---
title: "Env::Dot::ScriptFunctions(3)"
name: "env-dot-scriptfunctions"
section: "3"
letter: "e"
url: "/docs/linux/man/3-env-dot-scriptfunctions/"
description: "Env::Dot::ScriptFunctions – Read environment variables from a .env file"
---

<p>Env::Dot::ScriptFunctions – Read environment variables from a .env file</p> <h2>VERSION</h2>
<p>version 0.022</p> <h2>SYNOPSIS</h2>
<pre><code>    use Env::Dot::ScriptFunctions qw( convert_variables_into_commands );</code></pre> <h2>STATUS</h2>
<p>This module is currently being developed so changes in the API are possible, though not likely.</p>
<p>This package just contains functions for use in the main package Env::Dot and in the command line tool <b>envdot</b>.</p> <h2>FUNCTIONS</h2>
<p>No functions are automatically exported to the calling namespace.</p> <h3><b>convert_variables_into_commands()</b></h3>
<p># Return all variables from the <i>.env</i> file # as a list of hashes (name/value pairs). # This list is created in the same order the variables # are read from the files and may therefore contain # the same variable several times.</p> <h2>AUTHOR</h2>
<p>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mikko Koivunalho.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
