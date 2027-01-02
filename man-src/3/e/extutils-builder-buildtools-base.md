---
title: "ExtUtils::Builder::BuildTools::Base(3)"
name: "extutils-builder-buildtools-base"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-buildtools-base/"
description: "ExtUtils::Builder::BuildTools::Base – A base class for BuildTools implementations."
---

<p>ExtUtils::Builder::BuildTools::Base – A base class for BuildTools implementations.</p> <h2>VERSION</h2>
<p>version 0.037</p> <h2>DESCRIPTION</h2>
<p>This is a base-class for providers of compiler configuration. It defines the following delegates:</p> <h3>compile($source, $target, %options)</h3>
<p>This compiles $source to $target. It takes the following optional arguments:</p>
<dl> 
<dt>type</dt> 
<dd>The type of the final product. This must be one of:</dd>
</dl> <ul> <li>executable <p>An executable to be run. This is the default.</p> </li> <li>static-library <p>A static library to link against.</p> </li> <li>shared-library <p>A dynamic library to link against.</p> </li> <li>loadable-object <p>A loadable extension. On most platforms this is the same as a dynamic library, but some (Mac) make a distinction between these two.</p> </li>
</ul> <p>Note that if you first compile for a static library that will later be linked into a shared library, you need to pick 'shared-library' here.</p> <dl> 
<dt>profiles</dt> 
<dd>A list of profile that can be used when compiling and linking. One profile comes with this distribution: '@Perl', which sets up the appropriate things to compile/link with &quot;libperl&quot;.</dd> 
<dt>include_dirs</dt> 
<dd>A list of directories to add to the include path, e.g. &quot;['include', '.']&quot;.</dd> 
<dt>define</dt> 
<dd>A hash of preprocessor defines, e.g. &quot;{DEBUG =&gt; 1, HAVE_FEATURE =&gt; 0 }&quot;</dd> 
<dt>language</dt> 
<dd>The language to use for compilation. Valid values are &quot;C&quot; or &quot;C++&quot;.</dd> 
<dt>standard</dt> 
<dd>The language standard to use, e.g. &quot;c99&quot;, &quot;c11&quot;.</dd> 
<dt>extra_args</dt> 
<dd>A list of additional arguments to the compiler.</dd>
</dl> <h3>link(\@sources, $target, %options)</h3>
<dl> 
<dt>type</dt> 
<dd>This works the same as with &quot;compile&quot;.</dd> 
<dt>profile</dt> 
<dd>This works the same as with &quot;compile&quot;.</dd> 
<dt>language</dt> 
<dd>This works the same as with &quot;compile&quot;.</dd> 
<dt>libraries</dt> 
<dd>A list of libraries to link to. E.g. &quot;['z']&quot;.</dd> 
<dt>library_dirs</dt> 
<dd>A list of directories to find libraries in. E.g. &quot;['/opt/my-app/lib/']&quot;.</dd> 
<dt>extra_args</dt> 
<dd>A list of additional arguments to the linker.</dd>
</dl> <h3>object_file($basename, $dir = undef)</h3>
<p>Given a basename this will return the matching object file name.</p> <h3>library_file($basename, $dir = undef)</h3>
<p>Given a basename this will return the matching shared library file name.</p> <h3>static_library_file($basename, $dir = undef)</h3>
<p>Given a basename this will return the matching static library file name.</p> <h3>loadable_file($basename, $dir = undef)</h3>
<p>Given a basename this will return the matching loadable library file name.</p> <h3>executable_file($basename, $dir = undef)</h3>
<p>Given a basename this will return the matching executable file name.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
