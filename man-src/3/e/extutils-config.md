---
title: "ExtUtils::Config(3)"
name: "extutils-config"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-config/"
description: "ExtUtils::Config – A wrapper for perl's configuration"
---

<p>ExtUtils::Config – A wrapper for perl's configuration</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code> my $config = ExtUtils::Config-&gt;new();
 $config-&gt;get('installsitelib');</code></pre><h2>DESCRIPTION</h2>
<p>ExtUtils::Config is an abstraction around the %Config hash. By itself it is not a particularly interesting module by any measure, however it ties together a family of modern toolchain modules.</p> <h2>METHODS</h2> <h3>new(\%config)</h3>
<p>Create a new ExtUtils::Config object. The values in &quot;\%config&quot; are used to initialize the object.</p> <h3>get($key)</h3>
<p>Get the value of $key. If not overridden it will return the value in %Config.</p> <h3>exists($key)</h3>
<p>Tests for the existence of $key.</p> <h3>but(\%keys)</h3>
<p>This creates a new &quot;ExtUtils::Config&quot; object based on the current one, but with the values in %keys replacing the current values. Any undefined value means it will be removed from the overriden set.</p> <h3><b>values_set()</b></h3>
<p>Get a hashref of all overridden values.</p> <h3><b>all_config()</b></h3>
<p>Get a hashref of the complete configuration, including overrides.</p> <h3><b>serialize()</b></h3>
<p>This method serializes the object to some kind of string. This can be useful for various caching purposes.</p> <h2>SEE ALSO</h2>
<ul> <li>Module::Build::Tiny</li> <li>ExtUtils::InstallPaths</li> <li>CPAN::Static::Install</li> <li>ExtUtils::HasCompiler</li> <li>ExtUtils::Builder</li> <li>CPAN::Requirements::Dynamic</li> <li>Devel::FindPerl</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Ken Williams &lt;kwilliams@cpan.org&gt;</li> <li>Leon Timmermans &lt;leont@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Ken Williams, Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
