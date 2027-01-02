---
title: "ExtUtils::Config::MakeMaker(3)"
name: "extutils-config-makemaker"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-config-makemaker/"
description: "ExtUtils::Config::MakeMaker – A ExtUtils::Config compatible wrapper for ExtUtils::MakeMaker's configuration."
---

<p>ExtUtils::Config::MakeMaker – A ExtUtils::Config compatible wrapper for ExtUtils::MakeMaker's configuration.</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code> my $config = ExtUtils::Config::MakeMaker-&gt;new($makemaker);</code></pre><h2>DESCRIPTION</h2>
<p>This object wraps ExtUtils::MakeMaker's idea of configuration in an ExtUtils::Config compatible interface. That means that if you pass a configuration argument to or in Makefile.PL (e.g. &quot;OPTIMIZE=-O3&quot;) it will show up in the config object (e.g. &quot;$config-&quot;get('optimize')&gt;.</p> <h2>METHODS</h2> <h3>new($makemaker)</h3>
<p>This creates a new &quot;ExtUtils::Config::MakeMaker&quot; object from a MakeMaker object.</p> <h3>get($key)</h3>
<p>Get the value of $key. If not overridden it will return the value in %Config.</p> <h3>exists($key)</h3>
<p>Tests for the existence of $key.</p> <h3><b>values_set()</b></h3>
<p>Get a hashref of all overridden values.</p> <h3><b>all_config()</b></h3>
<p>Get a hashref of the complete configuration, including overrides.</p> <h3><b>serialize()</b></h3>
<p>This method serializes the object to some kind of string. This can be useful for various caching purposes.</p> <h3><b>materialize()</b></h3>
<p>This turns this object into an actual &quot;ExtUtils::Config&quot; object.</p> <h3>but(%config)</h3>
<p>This returns a &quot;ExtUtils::Config&quot; object based on the current one but with the given entries overriden. If any value is &quot;undef&quot; it will revert to the official %Config value instead.</p> <h2>AUTHORS</h2>
<ul> <li>Ken Williams &lt;kwilliams@cpan.org&gt;</li> <li>Leon Timmermans &lt;leont@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Ken Williams, Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
