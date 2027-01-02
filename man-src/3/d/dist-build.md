---
title: "Dist::Build(3)"
name: "dist-build"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build/"
description: "Dist::Build – A modern module builder, author tools not included!"
---

<p>Dist::Build – A modern module builder, author tools not included!</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>DESCRIPTION</h2>
<p>&quot;Dist::Build&quot; is a Build.PL implementation. Unlike Module::Build::Tiny it is extensible, unlike Module::Build it uses a build graph internally which makes it easy to combine different customizations. It's typically extended by adding a &quot;.pl&quot; script in &quot;planner/&quot;. E.g.</p>

<pre> load_extension(&quot;Dist::Build::ShareDir&quot;);
 dist_sharedir('share', 'Foo-Bar');
 
 load_extension(&quot;Dist::Build::XS&quot;);
 load_extension(&quot;Dist::Build::XS::Alien&quot;);
 add_xs(
   alien         =&gt; 'foo',
   extra_sources =&gt; [ glob 'src/*.c' ],
 );
</pre> <h2>PLUGINS</h2>
<dl> 
<dt>•</dt> 
<dd>Dist::Build::XS <p>This plugin enables one to compile XS modules. It has a range of options, and a series of extensions that add to its capabilities.</p> </dd>
</dl> <ul> <li>Dist::Build::XS::Alien <p>This is used to link to an Alien library.</p> </li> <li>Dist::Build::XS::Conf <p>This wraps ExtUtils::Builder::Conf to detect headers, libraries and features.</p> </li> <li>Dist::Build::XS::Import <p>This can be used to import headers and flags as exported by Dist::Build::XS::Export.</p> </li> <li>Dist::Build::XS::PkgConfig <p>This adds flags for a given library as configured in its pkgconfig file.</p> </li> <li>Dist::Build::XS::WriteConstants <p>This integrates ExtUtils::Constant into the &quot;add_xs&quot; command.</p> </li>
</ul> 
<ul> <li>Dist::Build::ShareDir <p>This allows one to install sharedirs</p> </li> <li>Dist::Build::XS::Export <p>This allows one to export headers and flags, to be imported by Dist::Build::XS::Import</p> </li> <li>Dist::Build::DynamicPrereqs <p>This allows one to dynamically evaluate dependencies.</p> </li> <li>Dist::Build::Core <p>This module contains all commands used for the base actions of the module.</p> </li>
</ul> <h2>DELEGATES</h2>
<p>All the usual delegates of the ExtUtils::Builder::CPAN::Tool are defined on your planner, and additionally &quot;install_paths&quot;.</p>
<ul> <li>meta <p>A CPAN::Meta object representing the &quot;META.json&quot; file.</p> </li> <li>distribution <p>The name of the distribution</p> </li> <li>version <p>The version of the distribution</p> </li> <li>main_module <p>The main module of the distribution.</p> </li> <li>perl_path <p>The path to the perl executable.</p> </li> <li>config <p>The ExtUtils::Config object for this build</p> </li> <li>install_paths <p>The ExtUtils::InstallPaths object for this build.</p> </li> <li>is_os(@os_names) <p>This returns true if the current operating system matches any of the listed ones.</p> </li> <li>is_os_type($os_type) <p>This returns true if the type of the OS matches $os_type. Legal values are &quot;Unix&quot;, &quot;Windows&quot; and &quot;VMS&quot;.</p> </li> <li>verbose <p>The value of the &quot;verbose&quot; command line argument.</p> </li> <li>uninst <p>The value of the &quot;uninst&quot; command line argument.</p> </li> <li>jobs <p>The value of the &quot;jobs&quot; command line argument.</p> </li> <li>pureperl_only <p>The value of the &quot;pureperl_only&quot; command line argument.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
