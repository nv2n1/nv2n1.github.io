---
title: "Module::Implementation(3)"
name: "module-implementation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-implementation/"
description: "Module::Implementation – Loads one of several alternate underlying implementations for a module"
---

<p>Module::Implementation – Loads one of several alternate underlying implementations for a module</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo::Bar;
  use Module::Implementation;
  BEGIN {
      my $loader = Module::Implementation::build_loader_sub(
          implementations =&gt; [ 'XS',  'PurePerl' ],
          symbols         =&gt; [ 'run', 'check' ],
      );
      $loader-&gt;();
  }
  package Consumer;
  # loads the first viable implementation
  use Foo::Bar;</code></pre><h2>DESCRIPTION</h2>
<p>This module abstracts out the process of choosing one of several underlying implementations for a module. This can be used to provide XS and pure Perl implementations of a module, or it could be used to load an implementation for a given OS or any other case of needing to provide multiple implementations.</p>
<p>This module is only useful when you know all the implementations ahead of time. If you want to load arbitrary implementations then you probably want something like a plugin system, not this module.</p> <h2>API</h2>
<p>This module provides two subroutines, neither of which are exported.</p> <h3>Module::Implementation::build_loader_sub(...)</h3>
<p>This subroutine takes the following arguments.</p>
<ul> <li>implementations <p>This should be an array reference of implementation names. Each name should correspond to a module in the caller's namespace.</p> <p>In other words, using the example in the &quot;SYNOPSIS&quot;, this module will look for the &quot;Foo::Bar::XS&quot; and &quot;Foo::Bar::PurePerl&quot; modules.</p> <p>This argument is required.</p> </li> <li>symbols <p>A list of symbols to copy from the implementation package to the calling package.</p> <p>These can be prefixed with a variable type: &quot;$&quot;, &quot;@&quot;, &quot;%&quot;, &quot;&amp;&quot;, or &quot;*)&quot;. If no prefix is given, the symbol is assumed to be a subroutine.</p> <p>This argument is optional.</p> </li>
</ul>
<p>This subroutine <i>returns</i> the implementation loader as a sub reference.</p>
<p>It is up to you to call this loader sub in your code.</p>
<p>I recommend that you <i>do not</i> call this loader in an &quot;import()&quot; sub. If a caller explicitly requests no imports, your &quot;import()&quot; sub will not be run at all, which can cause weird breakage.</p> <h3>Module::Implementation::implementation_for($package)</h3>
<p>Given a package name, this subroutine returns the implementation that was loaded for the package. This is not a full package name, just the suffix that identifies the implementation. For the &quot;SYNOPSIS&quot; example, this subroutine would be called as &quot;Module::Implementation::implementation_for('Foo::Bar')&quot;, and it would return &quot;XS&quot; or &quot;PurePerl&quot;.</p> <h2>HOW THE IMPLEMENTATION LOADER WORKS</h2>
<p>The implementation loader works like this ...</p>
<p>First, it checks for an %ENV var specifying the implementation to load. The env var is based on the package name which loads the implementations. The &quot;::&quot; package separator is replaced with &quot;_&quot;, and made entirely upper-case. Finally, we append &quot;_IMPLEMENTATION&quot; to this name.</p>
<p>So in our &quot;SYNOPSIS&quot; example, the corresponding %ENV key would be &quot;FOO_BAR_IMPLEMENTATION&quot;.</p>
<p>If this is set, then the loader will <b>only</b> try to load this one implementation.</p>
<p>If the env var requests an implementation which doesn't match one of the implementations specified when the loader was created, an error is thrown.</p>
<p>If this one implementation fails to load then loader throws an error. This is useful for testing. You can request a specific implementation in a test file by writing something like this:</p>

<pre>  BEGIN { $ENV{FOO_BAR_IMPLEMENTATION} = 'XS' }
  use Foo::Bar;
</pre>
<p>If the environment variable is <i>not</i> set, then the loader simply tries the implementations originally passed to &quot;Module::Implementation&quot;. The implementations are tried in the order in which they were originally passed.</p>
<p>The loader will use the first implementation that loads without an error. It will copy any requested symbols from this implementation.</p>
<p>If none of the implementations can be loaded, then the loader throws an exception.</p>
<p>The loader returns the name of the package it loaded.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
