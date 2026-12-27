---
title: "CPAN::Plugin(3)"
name: "cpan-plugin"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-plugin/"
description: "CPAN::Plugin – Base class for CPAN shell extensions"
---

<p>CPAN::Plugin – Base class for CPAN shell extensions</p> <h2>SYNOPSIS</h2>
<pre><code>   package CPAN::Plugin::Flurb;
   use parent 'CPAN::Plugin';
   sub post_test {
     my ($self, $distribution_object) = @_;
     $self = $self-&gt;new (distribution_object =&gt; $distribution_object);
     ...;
   }</code></pre><h2>DESCRIPTION</h2> <h3>Alpha Status</h3>
<p>The plugin system in the CPAN shell was introduced in version 2.07 and is still considered experimental.</p> <h3>How Plugins work?</h3>
<p>See &quot;Plugin support&quot; in CPAN.</p> <h2>METHODS</h2> <h3>plugin_requires</h3>
<p>returns list of packages given plugin requires for functionality. This list is evaluated using &quot;CPAN-&gt;use_inst&quot; method.</p> <h3>distribution_object</h3>
<p>Get current distribution object.</p> <h3>distribution</h3> <h3>distribution_info</h3> <h3>build_dir</h3>
<p>Simple delegatees for misc parameters derived from distribution</p> <h3>is_xs</h3>
<p>Predicate to detect whether package contains XS.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradnik &lt;barney@cpan.org&gt;</p>
