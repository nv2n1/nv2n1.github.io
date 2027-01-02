---
title: "Dist::Build::Util(3)"
name: "dist-build-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-util/"
description: "Dist::Build::Util – Utility functions for Dist::Build"
---

<p>Dist::Build::Util – Utility functions for Dist::Build</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> use Dist::Build::Util 'module_dir';
 say module_dir('Dist::Build');</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a collection of utility functions for Dist::Build. Currently it contains only sharedir functions, but in the future more functions may be added.</p> <h2>FUNCTIONS</h2> <h3>dist_dir</h3>
<pre>  # Get a distribution's shared files directory
  my $dir = dist_dir('My-Distribution');
</pre>
<p>The &quot;dist_dir&quot; function takes a single parameter of the name of an installed (CPAN or otherwise) distribution, and locates the shared data directory created at install time for it.</p>
<p>Returns the directory path as a string, or dies if it cannot be located or is not readable.</p>
<p>This is part of the &quot;:sharedir&quot; export group.</p> <h3>module_dir</h3>
<pre>  # Get a module's shared files directory
  my $dir = module_dir('My::Module');
</pre>
<p>The &quot;module_dir&quot; function takes a single parameter of the name of an installed (CPAN or otherwise) module, and locates the shared data directory created at install time for it.</p>
<p>Returns the directory path as a string, or dies if it cannot be located or is not readable.</p>
<p>This is part of the &quot;:sharedir&quot; export group.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
