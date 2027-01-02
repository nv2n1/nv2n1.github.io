---
title: "Dist::Build::XS::Export(3)"
name: "dist-build-xs-export"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-xs-export/"
description: "Dist::Build::XS::Export – Dist::Build extension to export headers for other XS modules"
---

<p>Dist::Build::XS::Export – Dist::Build extension to export headers for other XS modules</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> load_extension('Dist::Build::XS::Export');
 export_headers(
     module =&gt; 'Foo::Bar',
     dir    =&gt; 'include',
 );</code></pre><h2>DESCRIPTION</h2>
<p>This &quot;Dist::Build&quot; extension will export headers for your module, so they can be used by other modules using &quot;Dist::Build::Import&quot;.</p> <h2>METHODS</h2> <h3>export_headers</h3>
<p>This copies the given header for the appropriate module to the approriate sharedir.</p>
<ul> <li>module <p>The name of the module to export. This defaults to the main module.</p> </li> <li>dir <p>The directory to export (e.g. 'include').</p> </li> <li>file <p>A file (or a list of files) to export (e.g. 'foo.h').</p> </li>
</ul>
<p>At least one of &quot;dir&quot; and &quot;file&quot; must be defined. Note that this function can be called multiple times (e.g. for multiple modules).</p> <h3>export_typemap</h3>
<p>This exports the typemap of this module.</p>
<ul> <li>module <p>The name of the module to export. This defaults to the main module.</p> </li> <li>filename <p>The name of the typemap. This defaults to <i>typemap</i>.</p> </li>
</ul> <h3>export_flags</h3>
<p>This stores the given flags for the module in the appropriate sharedir. The module can be set using the &quot;module&quot; named argument but will default to the main module of the dist. The &quot;include_dirs&quot;, &quot;defines&quot;, &quot;extra_compiler_flags&quot;, &quot;libraries&quot;, &quot;library_dirs&quot;, &quot;extra_linker_flags&quot; arguments are all stored as-is.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
