---
title: "Dist::Build::XS::Alien(3)"
name: "dist-build-xs-alien"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-xs-alien/"
description: "Dist::Build::XS::Alien – Dist::Build extension to use Alien modules."
---

<p>Dist::Build::XS::Alien – Dist::Build extension to use Alien modules.</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> load_extension('Dist::Build::XS');
 load_extension('Dist::Build::XS::Alien');
 add_xs(
     module =&gt; 'Foo::Bar',
     alien  =&gt; 'xz',
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module is an extension of Dist::Build::XS, adding an additional argument to the &quot;add_xs&quot; function: &quot;alien&quot; (or alternatively &quot;external&quot;). It will add the appropriate arguments for that alien module to the build. It can be either a string or a list of strings. If the strings don't contain &quot;::&quot; they're prepended with 'Alien::' before the module is loaded.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
