---
title: "Dist::Build::XS::Import(3)"
name: "dist-build-xs-import"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-xs-import/"
description: "Dist::Build::XS::Import – Dist::Build extension to import headers for other XS modules"
---

<p>Dist::Build::XS::Import – Dist::Build extension to import headers for other XS modules</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> load_extension('Dist::Build::XS');
 load_extension('Dist::Build::XS::Import');
 add_xs(
     module =&gt; 'Foo::Bar',
     import =&gt; 'My::Dependency',
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module is an extension of Dist::Build::XS, adding an additional argument to the &quot;add_xs&quot; function: &quot;import&quot;. It is a counterpart to Dist::Build::XS::Export) will add the include dir, typemap and compilation flags for the given module.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
