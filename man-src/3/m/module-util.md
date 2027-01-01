---
title: "Module::Util(3)"
name: "module-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-util/"
description: "Module::Util – Module name tools and transformations"
---

<p>Module::Util – Module name tools and transformations</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Util qw( :all );
    $valid = is_valid_module_name $potential_module;
    $relative_path = module_path $module_name;
    $file_system_path = module_fs_path $module_name;
    # load module at runtime
    require module_path $module_name;
    # (see perldoc -f require for limitations of this approach.)</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a few useful functions for manipulating module names. Its main aim is to centralise some of the functions commonly used by modules that manipulate other modules in some way, like converting module names to relative paths.</p> <h2>EXPORTS</h2>
<p>Nothing by default.</p>
<p>Use the tag :all to import all functions.</p> <h2>FUNCTIONS</h2> <h3>is_valid_module_name</h3>
<pre>    $bool = is_valid_module_name($module)
</pre>
<p>Returns true if $module looks like a module name, false otherwise.</p> <h3>module_is_loaded</h3>
<pre>    $abs_path_or_hook = module_is_loaded($module)
</pre>
<p>Returns the %INC entry for the given module. This is usually the absolute path of the module, but sometimes it is the hook object that loaded it.</p>
<p>See perldoc -f require</p>
<p>Equivalent to:</p>

<pre>    $INC{module_path($module)};
</pre>
<p>Except that invalid module names simply return false without generating warnings.</p> <h3>find_installed</h3>
<pre>    $path = find_installed($module, [@inc])
</pre>
<p>Returns the first found installed location of the given module. This is always an absolute filesystem path, even if it is derived from a relative path in the include list.</p>
<p>By default, @INC is searched, but this can be overridden by providing extra arguments.</p>

<pre>    # look in @INC
    $path = find_installed(&quot;Module::Util&quot;)
    # look only in lib and blib/lib, not in @INC
    $path = find_installed(&quot;Module::Util&quot;, 'lib', 'blib/lib')
</pre>
<p>Note that this will ignore any references in the search path, so it doesn't necessarily follow that the module cannot be successfully &quot;require&quot;d if this returns nothing.</p> <h3>all_installed</h3>
<pre>    @paths = all_installed($module, [@inc])
</pre>
<p>Like find_installed, but will return multiple results if the module is installed in multiple locations.</p> <h3>find_in_namespace</h3>
<pre>    @modules = find_in_namespace($namespace, [ @inc ])
</pre>
<p>Searches for modules under a given namespace in the search path (@INC by default).</p>

<pre>    find_in_namespace(&quot;My::Namespace&quot;);
</pre>
<p>Returns unique installed module names under the namespace. Note that this does not include the passed-in name, even if it is the name of an installed module.</p>
<p>Use of an empty string as the namespace returns all modules in @inc.</p> <h3>module_path</h3>
<pre>    $path = module_path($module)
</pre>
<p>Returns a relative path in the form used in %INC. Which I am led to believe is always a unix file path, regardless of the platform.</p>
<p>If the argument is not a valid module name, nothing is returned.</p> <h3>module_fs_path</h3>
<pre>    $path = module_fs_path($module)
</pre>
<p>Like module_path, but returns the path in the native filesystem format.</p>
<p>On unix systems, this should be identical to module_path.</p> <h3>path_to_module</h3>
<pre>    $module = path_to_module($path)
</pre>
<p>Transforms a relative unix file path into a module name.</p>

<pre>    # Print loaded modules as module names instead of paths:
    print join(&quot;\n&quot;, map { path_to_module($_) } keys %INC
</pre>
<p>Returns undef if the resulting module name is not valid.</p> <h3>fs_path_to_module</h3>
<pre>    $module = fs_path_to_module($fs_path)
</pre>
<p>Transforms relative filesystem paths into module names.</p>

<pre>    # on windows:
    fs_path_to_module(&quot;Module\\Util.pm&quot;)
    # returns Module::Util
</pre>
<p>Returns undef if the resulting module is not valid.</p> <h3>module_path_parts</h3>
<pre>    @parts = module_path_parts($module_name)
</pre>
<p>Returns the module name split into parts suitable for feeding to File::Spec-&gt;catfile.</p>

<pre>    module_path_parts('Module::Util')
    # returns ('Module', 'Util.pm')
</pre>
<p>If the module name is invalid, nothing is returned.</p> <h3>canonical_module_name</h3>
<pre>    $module = canonical_module_name($module);
</pre>
<p>Returns the canonical module name for the given module. This basically consists of eliminating any apostrophe symbols and replacing them with '::'.</p>

<pre>    canonical_module_name(&quot;Acme::Don't&quot;); # Acme::Don::t
</pre>
<p>Returns undef if the name is not valid.</p> <h3>module_name_parts</h3>
<pre>    @parts = module_name_parts($module);
</pre>
<p>Returns a list of name parts for the given module.</p>

<pre>    module_name_parts('Acme::Example); # ('Acme', 'Example')
</pre> <h2>BUGS</h2>
<p>None known. Please report any found.</p> <h2>SEE ALSO</h2>
<p>pm_which, a command-line utility for finding installed perl modules that is bundled with this module.</p>
<p>Other, similar CPAN modules:</p>
<p>Class::Inspector, Module::Info,</p>
<p>Module::Require, UNIVERSAL::require, Module::Runtime</p>
<p>perldoc -f require</p> <h2>AUTHOR</h2>
<p>Matt Lawrence &lt;mattlaw@cpan.org&gt;</p> <h2>THANKS</h2>
<p>Alexander Kuehne, Adrian Lai and Daniel Lukasiak for submitting patches.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 Matt Lawrence, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
