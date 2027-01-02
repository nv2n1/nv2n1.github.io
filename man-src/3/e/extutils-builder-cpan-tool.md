---
title: "ExtUtils::Builder::CPAN::Tool(3)"
name: "extutils-builder-cpan-tool"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-cpan-tool/"
description: "ExtUtils::Builder::CPAN::Tool – A base implementation for CPAN build scripts."
---

<p>ExtUtils::Builder::CPAN::Tool – A base implementation for CPAN build scripts.</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> my $planner = ExtUtils::Builder::Planner-&gt;new;
 $planner-&gt;create_phony($_) for qw/code manify dynamic/;
 $planner-&gt;create_phony('all', qw/code manify dynamic/);
 $planner-&gt;load_extension('ExtUtils::Builder::CPAN::Tool');
 $planner-&gt;new_scope-&gt;run_dsl($_) for glob 'planner/*.pl';
 my $plan = $planner-&gt;materialize;
 $plan-&gt;run('all');</code></pre><h2>DESCRIPTION</h2>
<p>This provides a base implementation of the CPAN build script protocol. Known specializations of this extension are Dist::Build and ExtUtils::Builder::MakeMaker.</p> <h2>DELEGATES</h2> <h3>config</h3>
<p>The ExtUtils::Config (or compatible) object for this build.</p> <h3>meta</h3>
<p>A CPAN::Meta object representing the metadata for this distribution. By default this will just load the <i>META.json</i> in the current directory.</p> <h3>distribution</h3>
<p>The name of the distribution</p> <h3>version</h3>
<p>The version of the distribution (as a version object).</p> <h3>main_module</h3>
<p>The main module of the distribution.</p> <h3>perl_path</h3>
<p>The path to the perl executable.</p> <h3>is_os(@os_names)</h3>
<p>This returns true if the current operating system matches any of the listed ones.</p> <h3>is_os_type($os_type)</h3>
<p>This returns true if the type of the OS matches $os_type. Legal values are &quot;Unix&quot;, &quot;Windows&quot; and &quot;VMS&quot;.</p> <h3>verbose</h3>
<p>The requested verbosity. By default this is a stub that always returns false.</p> <h3>uninst</h3>
<p>The value of the &quot;uninst&quot; command line argument. By default this is a stub that always returns false.</p> <h3>jobs</h3>
<p>The requested number of jobs for this build. By default this is a stub that always returns 1.</p> <h3>pureperl_only</h3>
<p>The value of the pureperl_only argument. By default this is a stub that always returns false.</p> <h3>new_planner.</h3>
<p>This creates a new planner, sharing a configuration object with the current one.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
