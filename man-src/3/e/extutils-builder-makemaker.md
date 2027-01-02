---
title: "ExtUtils::Builder::MakeMaker(3)"
name: "extutils-builder-makemaker"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-makemaker/"
description: "ExtUtils::Builder::MakeMaker – A MakeMaker consumer for ExtUtils::Builder Plan objects"
---

<p>ExtUtils::Builder::MakeMaker – A MakeMaker consumer for ExtUtils::Builder Plan objects</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> use ExtUtils::MakeMaker;
 use ExtUtils::Builder::MakeMaker;
 ...
 WriteMakeFile(
   NAME =&gt; 'Foo',
   VERSION =&gt; 0.001,
 );
 sub MY::make_plans {
   my ($self, $planner) = @_;
   $planner-&gt;load_extension('Some::Module');
   ... # Add plans to $planner
 }</code></pre><h2>DESCRIPTION</h2>
<p>This MakeMaker extension will call any &quot;.pl&quot; files in &quot;/planner&quot; as DSL files, these are run in a new scope so delegates don't leak out; these entries will be added to your Makefile.. It will also call your &quot;MY::make_plans&quot; method with a ExtUtils::Builder::Planner as argument so that you can customize the build in the <i>Makefile.PL</i> itself. Typically one would make their target a dependency of a MakeMaker entry like &quot;code&quot; (for perl) or &quot;dynamic&quot; (for XS).</p> <h2>DELEGATES</h2>
<p>This will define all delegates of ExtUtils::Builder::CPAN::Tool in your planner:</p>
<ul> <li>meta <p>A CPAN::Meta object representing the &quot;META.json&quot; file.</p> </li> <li>distribution <p>The name of the distribution</p> </li> <li>version <p>The version of the distribution</p> </li> <li>main_module <p>The main module of the distribution.</p> </li> <li>perl_path <p>The path to the perl executable.</p> </li> <li>config <p>The ExtUtils::Config::MakeMaker object for this build</p> </li> <li>is_os(@os_names) <p>This returns true if the current operating system matches any of the listed ones.</p> </li> <li>is_os_type($os_type) <p>This returns true if the type of the OS matches $os_type. Legal values are &quot;Unix&quot;, &quot;Windows&quot; and &quot;VMS&quot;.</p> </li> <li>verbose <p>This is always false.</p> </li> <li>uninst <p>The value of the &quot;uninst&quot; command line argument.</p> </li> <li>jobs <p>This is always 1.</p> </li> <li>pureperl_only <p>The value of the &quot;PUREPERL_ONLY&quot; command line argument.</p> </li>
</ul>
<p>These are the same ones as Dist::Build sets except &quot;install_paths&quot; is missing.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
