---
title: "CLI::Simple::Shell(3)"
name: "cli-simple-shell"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-simple-shell/"
description: "cli-simple – Scaffold a new project from a .yml file"
---

<p>cli-simple – Scaffold a new project from a .yml file</p> <h2>SYNOPSIS</h2>
<pre><code> cat &gt;my-project.yml &lt;&lt;EOF
---
commands:
  foo: MyProject::Role::Foo
  bar: MyProject::Role::Bar</code></pre><p>options: - help|h - verbose|v - type|t=s - output|o=s</p><p>default_options: type: json</p><p>extra_options: - buz EOF</p><pre><code>  cli-simple -scaffold my-project.yml</code></pre><p>Commands:</p><pre><code> -scaffold &lt;spec-file&gt;   Scaffold role stubs from an existing modulino</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;cli-simple&quot; script's sole use is to scaffold a new project from a .yml file. You can also run the same command from any &quot;CLI::Simple&quot; based modulino script.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See &lt;https://dev.perl.org/licenses/&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>CLI::Simple</p> <h2>AUTHOR</h2>
<p>Rob Lauer - &lt;rlauer@treasurersbriefcase.com&gt;</p>
