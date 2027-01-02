---
title: "Dist::Build::ShareDir(3)"
name: "dist-build-sharedir"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-sharedir/"
description: "Dist::Build::ShareDir – Sharedir support for Dist::Build"
---

<p>Dist::Build::ShareDir – Sharedir support for Dist::Build</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> load_extension("Dist::Build::ShareDir");
 dist_sharedir('share', 'Foo-Bar');
 module_sharedir('foo', 'Foo::Bar');</code></pre><h2>DESCRIPTION</h2>
<p>This Dist::Build extension implements sharedirs. It does not take any arguments at loading time, and exposts two functions to the planner:</p> <h3>dist_sharedir($dir, $distribution)</h3>
<p>This marks $dir as the source sharedir for the distribution $distribution. If $distribution isn't given, it defaults to the &quot;distribution&quot; of the planner.</p> <h3>module_sharedir($dir, $module_name)</h3>
<p>This marks $dir as the source sharedir for the module $module_name. If $module_name isn't given, it defaults to the &quot;main_module&quot; of the planner.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
