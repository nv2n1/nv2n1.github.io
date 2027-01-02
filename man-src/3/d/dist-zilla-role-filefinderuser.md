---
title: "Dist::Zilla::Role::FileFinderUser(3)"
name: "dist-zilla-role-filefinderuser"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-filefinderuser/"
description: "Dist::Zilla::Role::FileFinderUser – something that uses FileFinder plugins"
---

<p>Dist::Zilla::Role::FileFinderUser – something that uses FileFinder plugins</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This role enables you to search for files in the dist. This makes it easy to find specific files and have the code factored out to common methods.</p>
<p>Here's an example of a finder: ( taken from AutoPrereqs )</p>

<pre>  with 'Dist::Zilla::Role::FileFinderUser' =&gt; {
      default_finders  =&gt; [ ':InstallModules', ':ExecFiles' ],
  };
</pre>
<p>Then you use it in your code like this:</p>

<pre>  foreach my $file ( @{ $self-&gt;found_files }) {
    # $file is an object! Look at L&lt;Dist::Zilla::Role::File&gt;
  }
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>finder_arg_names</h3>
<p>Define the name of the attribute which will hold this finder. Be sure to specify different names if you have multiple finders!</p>
<p>This is an ArrayRef.</p>
<p>Default: [ qw( finder ) ]</p> <h3>default_finders</h3>
<p>This attribute is an arrayref of plugin names for the default plugins the consuming plugin will use as finders.</p>
<p>Example: &quot;[ qw( :InstallModules :ExecFiles ) ]&quot;</p>
<p>The default finders are:</p>
<dl> 
<dt>:InstallModules</dt> 
<dd>Searches your lib/ directory for pm/pod files</dd> 
<dt>:IncModules</dt> 
<dd>Searches your inc/ directory for pm files</dd> 
<dt>:MainModule</dt> 
<dd>Finds the &quot;main_module&quot; of your dist</dd> 
<dt>:TestFiles</dt> 
<dd>Searches your t/ directory and lists the files in it.</dd> 
<dt>:ExtraTestFiles</dt> 
<dd>Searches your xt/ directory and lists the files in it.</dd> 
<dt>:ExecFiles</dt> 
<dd>Searches your distribution for executable files. Hint: Use the Dist::Zilla::Plugin::ExecDir plugin to mark those files as executables.</dd> 
<dt>:PerlExecFiles</dt> 
<dd>A subset of &quot;:ExecFiles&quot; limited just to perl scripts (those ending with <i>.pl</i>, or with a recognizable perl shebang).</dd> 
<dt>:ShareFiles</dt> 
<dd>Searches your ShareDir directory and lists the files in it. Hint: Use the Dist::Zilla::Plugin::ShareDir plugin to set up the sharedir.</dd> 
<dt>:AllFiles</dt> 
<dd>Returns all files in the distribution.</dd> 
<dt>:NoFiles</dt> 
<dd>Returns nothing.</dd>
</dl> <h3>method</h3>
<p>This will be the name of the subroutine installed in your package for this finder. Be sure to specify different names if you have multiple finders!</p>
<p>Default: found_files</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
