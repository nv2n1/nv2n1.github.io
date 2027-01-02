---
title: "Test::File::ShareDir(3)"
name: "test-file-sharedir"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-file-sharedir/"
description: "Test::File::ShareDir – Create a Fake ShareDir for your modules for testing."
---

<p>Test::File::ShareDir – Create a Fake ShareDir for your modules for testing.</p> <h2>VERSION</h2>
<p>version 1.001002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More;
    # use FindBin; optional
    use Test::File::ShareDir
        # -root =&gt; "$FindBin::Bin/../" # optional,
        -share =&gt; {
            -module =&gt; { 'My::Module' =&gt; 'share/MyModule' }
            -dist   =&gt; { 'My-Dist'    =&gt; 'share/somefolder' }
        };
    use My::Module;
    use File::ShareDir qw( module_dir dist_dir );
    module_dir( 'My::Module' ) # dir with files from $dist/share/MyModule
    dist_dir( 'My-Dist' ) # dir with files from $dist/share/somefolder</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Test::File::ShareDir&quot; is some low level plumbing to enable a distribution to perform tests while consuming its own &quot;share&quot; directories in a manner similar to how they will be once installed.</p>
<p>This allows &quot;File::ShareDir&quot; to see the <i>latest</i> version of content instead of simply whatever is installed on whichever target system you happen to be testing on.</p>
<p><b>Note:</b> This module only has support for creating 'new' style share dirs and are NOT compatible with old File::ShareDirs.</p>
<p>For this reason, unless you have File::ShareDir 1.00 or later installed, this module will not be usable by you.</p> <h2>SIMPLE INTERFACE</h2>
<p>Starting with version 0.4.0, there are a few extra interfaces you can use.</p>
<p>These will probably be more useful, and easier to grok, because they don't have a layer of indirection in order to simultaneously support both &quot;Module&quot; and &quot;Dist&quot; &quot;ShareDir&quot;'s.</p> <h3>Simple Exporter Interfaces</h3>
<p><i></i><i>&quot;Test::File::ShareDir::Dist&quot;</i><i></i></p>
<p>&quot;Test::File::ShareDir::Dist&quot; provides a simple export interface for making &quot;TempDir&quot; &quot;ShareDir&quot;'s from a given path:</p>

<pre>    use Test::File::ShareDir::Dist { &quot;Dist-Name&quot; =&gt; &quot;share/&quot; };
</pre>
<p>This will automatically create a &quot;ShareDir&quot; for &quot;Dist-Name&quot; in a &quot;TempDir&quot; based on the contents of &quot;CWD/share/&quot;</p>
<p>See &quot;Test::File::ShareDir::Dist&quot; for details.</p>
<p><i></i><i>&quot;Test::File::ShareDir::Module&quot;</i><i></i></p>
<p>&quot;Test::File::ShareDir::Module&quot; provides a simple export interface for making &quot;TempDir&quot; &quot;ShareDir&quot;'s from a given path:</p>

<pre>    use Test::File::ShareDir::Module { &quot;Module::Name&quot; =&gt; &quot;share/&quot; };
</pre>
<p>This will automatically create a &quot;ShareDir&quot; for &quot;Module::Name&quot; in a &quot;TempDir&quot; based on the contents of &quot;CWD/share/&quot;</p>
<p>See &quot;Test::File::ShareDir::Module&quot; for details.</p> <h3>Simple Object Oriented Interfaces</h3>
<p><i></i><i>&quot;Test::File::ShareDir::Object::Dist&quot;</i><i></i></p>
<p>&quot;Test::File::ShareDir::Object::Dist&quot; provides a simple object oriented interface for making &quot;TempDir&quot; &quot;ShareDir&quot;'s from a given path:</p>

<pre>    use Test::File::ShareDir::Object::Dist;
    my $obj = Test::File::ShareDir::Object::Dist-&gt;new( dists =&gt; { &quot;Dist-Name&quot; =&gt; &quot;share/&quot; } );
    $obj-&gt;install_all_dists;
    $obj-&gt;register;
</pre>
<p>This will automatically create a &quot;ShareDir&quot; for &quot;Dist-Name&quot; in a &quot;TempDir&quot; based on the contents of &quot;CWD/share/&quot;</p>
<p>See &quot;Test::File::ShareDir::Object::Dist&quot; for details.</p>
<p><i></i><i>&quot;Test::File::ShareDir::Object::Module&quot;</i><i></i></p>
<p>&quot;Test::File::ShareDir::Object::Module&quot; provides a simple object oriented interface for making &quot;TempDir&quot; &quot;ShareDir&quot;'s from a given path:</p>

<pre>    use Test::File::ShareDir::Object::Module;
    my $obj = Test::File::ShareDir::Object::Module-&gt;new( modules =&gt; { &quot;Module::Name&quot; =&gt; &quot;share/&quot; } );
    $obj-&gt;install_all_modules;
    $obj-&gt;register;
</pre>
<p>This will automatically create a &quot;ShareDir&quot; for &quot;Module::Name&quot; in a &quot;TempDir&quot; based on the contents of &quot;CWD/share/&quot;</p>
<p>See &quot;Test::File::ShareDir::Object::Module&quot; for details.</p> <h2>SCOPE LIMITED UTILITIES</h2>
<p>&quot;Test::File::ShareDir&quot; provides a few utility functions to aide in temporarily adjusting &quot;ShareDir&quot; behavior.</p>

<pre>    use Test::File::ShareDir qw( with_dist_dir with_module_dir );
    with_dist_dir({ 'Dist-Name' =&gt; 'Some/Path' }, sub {
      # dist_dir() now behaves differently here
    });
    with_module_dir({ 'Module::Name' =&gt; 'Some/Path' }, sub {
      # module_dir() now behaves differently here
    });
</pre>
<p>See &quot;EXPORTABLE FUNCTIONS&quot; for details.</p> <h2>IMPORTING</h2>
<p>Since 1.001000, there are 2 ways of passing arguments to &quot;import&quot;</p>

<pre>  use Foo { -root =&gt; ... options }, qw( functions to import );
  use Foo -optname =&gt; option, -optname =&gt; option, qw( functions to import );
</pre>
<p>Both should work, but the former might be less prone to accidental issues.</p> <h3>IMPORT OPTIONS</h3>
<p><i>-root</i></p>
<p>This parameter is the prefix the other paths are relative to.</p>
<p>If this parameter is not specified, it defaults to the Current Working Directory ( &quot;CWD&quot; ).</p>
<p>In versions prior to 0.3.0, this value was mandatory.</p>
<p>The rationale behind using &quot;CWD&quot; as the default value is as follows.</p>
<ul> <li>Most users of this module are likely to be using it to test distributions</li> <li>Most users of this module will be using it in &quot;$project/t/&quot; to load files from &quot;$project/share/&quot;</li> <li>Most &quot;CPAN&quot; tools run tests with &quot;CWD&quot; = $project</li>
</ul>
<p>Therefor, defaulting to &quot;CWD&quot; is a reasonably sane default for most people, but where it is not it can still be overridden.</p>

<pre>  -root =&gt; &quot;$FindBin::Bin/../&quot; # resolves to project root from t/ regardless of Cwd.
</pre>
<p><i>-share</i></p>
<p>This parameter is mandatory, and contains a &quot;hashref&quot; containing the data that explains what directories you want shared.</p>

<pre>  -share =&gt;  { ..... }
</pre>
<p>-module</p>
<p>&quot;-module&quot; contains a &quot;hashref&quot; mapping Module names to path names for module_dir style share dirs.</p>

<pre>  -share =&gt; {
    -module =&gt; { 'My::Module' =&gt; 'share/mymodule/', }
  }
  ...
  module_dir('My::Module')
</pre>
<p>Notedly, it is a &quot;hashref&quot;, which means there is a limitation of one share dir per module. This is simply because having more than one share dir per module makes no sense at all.</p>
<p>-dist</p>
<p>&quot;-dist&quot; contains a &quot;hashref&quot; mapping Distribution names to path names for dist_dir style share dirs. The same limitation applied to &quot;-module&quot; applies here.</p>

<pre>  -share =&gt; {
    -dist =&gt; { 'My-Dist' =&gt; 'share/mydist' }
  }
  ...
  dist_dir('My-Dist')
</pre> <h2>EXPORTABLE FUNCTIONS</h2> <h3>with_dist_dir</h3>
<p>Sets up a &quot;ShareDir&quot; environment with limited context.</p>

<pre>  # with_dist_dir(\%config, \&amp;sub);
  with_dist_dir( { 'Dist-Name' =&gt; 'share/' } =&gt; sub {
      # File::ShareDir resolves to a copy of share/ in this context.
  } );
</pre>
<p>%config can contain anything &quot;Test::File::ShareDir::Dist&quot; accepts.</p>
<dl> 
<dt>&quot;-root&quot;: Defaults to $CWD</dt> 
 
<dt>&quot;<i>$distName</i>&quot;: Declare $distName's &quot;ShareDir&quot;.</dt> 

</dl>
<p><i>Since 1.001000</i></p> <h3>with_module_dir</h3>
<p>Sets up a &quot;ShareDir&quot; environment with limited context.</p>

<pre>  # with_module_dir(\%config, \&amp;sub);
  with_module_dir( { 'Module::Name' =&gt; 'share/' } =&gt; sub {
      # File::ShareDir resolves to a copy of share/ in this context.
  } );
</pre>
<p>%config can contain anything &quot;Test::File::ShareDir::Module&quot; accepts.</p>
<dl> 
<dt>&quot;-root&quot;: Defaults to $CWD</dt> 
 
<dt>&quot;<i>$moduleName</i>&quot;: Declare $moduleName's &quot;ShareDir&quot;.</dt> 

</dl>
<p><i>Since 1.001000</i></p> <h2>THANKS</h2>
<p>Thanks to the &quot;#distzilla&quot; crew for ideas,suggestions, code review and debugging, even though not all of it made it into releases.</p>
<ul> <li>DOLMEN &lt;cpan:///author/dolmen&gt;</li> <li>ETHER &lt;cpan:///author/ether&gt;</li> <li>HAARG &lt;cpan:///author/haarg&gt;</li> <li>RJBS &lt;cpan:///author/rjbs&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentnl@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
