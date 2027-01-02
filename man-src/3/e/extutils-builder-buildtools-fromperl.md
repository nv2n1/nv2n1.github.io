---
title: "ExtUtils::Builder::BuildTools::FromPerl(3)"
name: "extutils-builder-buildtools-fromperl"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-buildtools-fromperl/"
description: "ExtUtils::Builder::BuildTools::FromPerl – compiler configuration, derived from perl's configuration"
---

<p>ExtUtils::Builder::BuildTools::FromPerl – compiler configuration, derived from perl's configuration</p> <h2>VERSION</h2>
<p>version 0.037</p> <h2>SYNOPSIS</h2>
<pre><code> my $planner = ExtUtils::Builder::Planner-&gt;new;
 $planner-&gt;load_extension('ExtUtils::Builder::BuildTools::FromPerl', 0.034,
         config =&gt; $config,
 );
 my $foo_o = $planner-&gt;object_name('foo');
 $planner-&gt;compile('foo.c', $foo_o, include_dirs =&gt; ['.']);
 my $foo_exe = $planner-&gt;executable_name('foo');
 $planner-&gt;link([ 'foo.o' ], $foo_exe, libraries =&gt; ['foo']);
 my $plan = $planner-&gt;materialize;
 $plan-&gt;run($foo_exe);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a ExtUtils::Builder::Planner::Extension that facilitates compiling object. It takes one named argument: &quot;config&quot;, an ExtUtils::Config (compatible) object.</p> <h2>METHODS</h2> <h3>add_methods(%options)</h3>
<p>This adds two delegate methods to the planner, &quot;compile&quot; and &quot;link&quot;. It takes named arguments that will be prefixed to the named arguments for all delegate calls. In practice, it's mainly useful with the &quot;config&quot;, &quot;profile&quot; and &quot;type&quot; arguments.</p>
<p>If your $planner has a &quot;config&quot; delegate, that will be used as default value for &quot;config&quot;.</p>
<p>This is usually not called directly, but through ExtUtils::Builder::Planner's &quot;load_extension&quot; method.</p> <h2>DELEGATES</h2>
<p>It inherits the following delegates from ExtUtils::Builder::BuildTools::Base.</p>
<dl> 
<dt>compile($source, $target, %options)</dt> 
 
<dt>link(\@sources, $target, %options)</dt> 
 
<dt>object_file($basename, $dir = undef)</dt> 
 
<dt>library_file($basename, $dir = undef)</dt> 
 
<dt>static_library_file($basename, $dir = undef)</dt> 
 
<dt>loadable_file($basename, $dir = undef)</dt> 
 
<dt>executable_file($basename, $dir = undef)</dt> 

</dl> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
