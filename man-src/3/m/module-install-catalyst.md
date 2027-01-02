---
title: "Module::Install::Catalyst(3)"
name: "module-install-catalyst"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-catalyst/"
description: "Module::Install::Catalyst – Module::Install extension for Catalyst."
---

<pre>  Module::Install::Catalyst - Module::Install extension for Catalyst
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use lib '.';
  use inc::Module::Install;
  name 'MyApp';
  all_from 'lib/MyApp.pm';
  requires 'Catalyst::Runtime' =&gt; '5.7014';
  catalyst_ignore('.*temp');
  catalyst_ignore('.*tmp');
  catalyst;
  WriteAll;</code></pre><h2>DESCRIPTION</h2>
<p>Module::Install extension for Catalyst.</p> <h2>METHODS</h2> <h3>catalyst</h3>
<p>Calls catalyst_files. Should be the last catalyst* command called in &quot;Makefile.PL&quot;.</p> <h3>catalyst_files</h3>
<p>Collect a list of all files a Catalyst application consists of and copy it inside the blib/lib/ directory. Files and directories that match the modules ignore list are excluded (see catalyst_ignore and catalyst_ignore_all).</p> <h3>catalyst_ignore_all(\@ignore)</h3>
<p>This function replaces the built-in default ignore list with the given list.</p> <h3>catalyst_ignore(@ignore)</h3>
<p>Add a regexp to the list of ignored patterns. Can be called multiple times.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
