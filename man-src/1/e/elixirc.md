---
title: "elixirc(1)"
name: "elixirc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elixirc/"
description: "elixirc – The Elixir compiler"
---

<p><code>elixirc</code> – The Elixir compiler</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>elixirc</code></td> <td>[<var>OPTIONS</var>] <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The compiler is intended for compilation one or more files containing the Elixir source code. The files should have the extension <i>.ex</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-o</code> <var>directory</var></dt> 
<dd>Places the output file in the specified directory. If the directory is not specified via the option, the current working directory will be used for the purpose.</dd> 
<dt><code>--erl</code> <var>parameters</var></dt> 
<dd>Serves the same purpose as ELIXIR_ERL_OPTIONS (see the <b>ENVIRONMENT</b> section).</dd> 
<dt><code>--ignore-module-conflict</code></dt> 
<dd>Disables warnings when a module was previously defined.</dd> 
<dt><code>--no-debug-info</code></dt> 
<dd>Disables producing debugging information.</dd> 
<dt><code>--no-docs</code></dt> 
<dd>Disables generating documentation.</dd> 
<dt><code>--warnings-as-errors</code></dt> 
<dd>Makes all warnings into errors.</dd> 
<dt><code>--verbose</code></dt> 
<dd>Activates verbose mode.</dd> 
<dt><code>--</code></dt> 
<dd>Separates the options passed to the compiler from the options passed to the executed code.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>ELIXIR_ERL_OPTIONS</code></dt> 
<dd>Allows passing parameters to the Erlang runtime.</dd> 
<dt><code>ERL_COMPILER_OPTIONS</code></dt> 
<dd>Allows passing parameters to the Erlang compiler (see erlc(1)).</dd>
</dl> <h2>SEE ALSO</h2>
<p>elixir(1), iex(1), mix(1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Elixir is maintained by The Elixir Team.</dt> <dd style="width: auto;"> </dd> 
<dt>This manual page was contributed by Evgeny Golyshev.</dt> <dd style="width: auto;"> </dd> 
<dt>Copyright (c) 2012 Plataformatec.</dt> <dd style="width: auto;"> </dd> 
<dt>Copyright (c) 2021 The Elixir Team.</dt> <dd style="width: auto;"> </dd>
</dl> <h2>INTERNET RESOURCES</h2>
<dl> 
<dt>Main website: https://elixir-lang.org</dt> <dd style="width: auto;"> </dd> 
<dt>Documentation: https://elixir-lang.org/docs.html</dt> <dd style="width: auto;"> </dd>
</dl>
