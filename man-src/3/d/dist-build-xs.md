---
title: "Dist::Build::XS(3)"
name: "dist-build-xs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-xs/"
description: "Dist::Build::XS – An XS implementation for Dist::Build"
---

<p>Dist::Build::XS – An XS implementation for Dist::Build</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> # planner/xs.pl
 load_extension('Dist::Build::XS');
 add_xs(
   module        =&gt; 'Foo::Bar',
   extra_sources =&gt; [ glob 'src/*.c' ],
   libraries     =&gt; [ 'foo' ],
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements support for XS for Dist::Build.</p> <h2>METHODS</h2> <h3>add_xs</h3>
<p>This method takes the following named arguments, all optional:</p>
<ul> <li>module <p>The name of the module to be compiled. This defaults to $main_module unless &quot;file&quot; is given, in which case the name is derived from the path.</p> </li> <li>version <p>The version of the module, defaulting to the dist version.</p> </li> <li>file <p>The name of the XS file. By default it's derived from the $module_name, e.g. &quot;lib/Foo/Bar.xs&quot; for &quot;Foo::Bar&quot;.</p> </li> <li>defines <p>This hash contains defines for the C files. E.g. &quot;{ DEBUG =&gt; 1 }&quot;.</p> </li> <li>include_dirs <p>A list of directories to add to the include path. For the xs file the directory it is in is automatically added to this list.</p> </li> <li>extra_sources <p>A list of C files to compile with this module. Instead of just a name, entries can also be a hash with the following entries:</p> </li>
</ul> <ul> <li>source <p>The name of the input file. Mandatory.</p> </li> <li>object <p>The name of the object that will be compiled. Will be derive from the source name by default.</p> </li> <li>include_dirs <p>An array containing additional include directories for this objects</p> </li> <li>defines <p>A hash containing additional defines for this object.</p> </li> <li>flags <p>An array containing additional flags for this compilation.</p> </li> <li>dependencies <p>An array containing additional dependencies for this compilation.</p> </li>
</ul> 
<ul> <li>extra_objects <p>A list of object files to link with the module.</p> </li> <li>extra_compiler_flags <p>Additional flags to feed to the compiler. This can either be an array or a (shell-quoted) string.</p> </li> <li>extra_sources <p>Extra C files to compile with this module.</p> </li> <li>library_dirs <p>Extra libraries to find libraries in.</p> </li> <li>libraries <p>Libraries to link to.</p> </li> <li>extra_linker_flags <p>Additional flags to feed to the compiler. This can either be an array or a (shell-quoted) string.</p> </li>
</ul> <h3>auto_xs</h3>
<p>This method is like &quot;add_xs&quot;, except that instead of taking &quot;module&quot; or &quot;file&quot; named arguments, it takes a &quot;dir&quot; argument (defaulting to 'lib'). It will search that directory for all XS files, and build them with the other arguments passed to this function.</p> <h2>EXTENSIONS</h2>
<p>Various extensions exist that modify the behavior of &quot;add_xs&quot;. Among these are:</p>
<ul> <li>Dist::Build::XS::Import <p>This adds an &quot;import&quot; argument to imports include directories and compilation flags exported by other modules using Dist::Build::XS::Export.</p> </li> <li>Dist::Build::XS::WriteConstants <p>This adds a &quot;write_constants&quot; argument, integrating ExtUtils::Constant.</p> </li> <li>Dist::Build::XS::Alien <p>This adds an &quot;alien&quot; argument to link to libraries using Alien::Base.</p> </li> <li>Dist::Build::XS::PkgConfig <p>This adds a &quot;pkg_config&quot; argument to link to libraries using &quot;pkg-config&quot; files.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
