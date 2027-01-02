---
title: "Module::Optimize(3)"
name: "module-optimize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-optimize/"
description: "Module::Optimize – Perl Module Optimization"
---

<p>Module::Optimize – Perl Module Optimization</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Module::Optimize -base;
    sub pmc_optimize {
        my ($self, $source) = @_;
        # Convert perl5 $source into semantically equivalent $compiled_output
        return $compiled_output;
    }</code></pre><p>In "Bar.pm":</p><pre><code>    package Bar;
    use Foo;</code></pre><p>or lexically:</p><pre><code>    package Bar;
    {
        use Foo;
        ...
    }</code></pre><p>To compile "Bar.pm" into "Bar.pmc":</p><pre><code>    perl -c Bar.pm</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a system for writing modules that <i>compile</i> other Perl modules.</p>
<p>Modules that use these compilation modules get compiled into some altered form the first time they are run. The result is cached into &quot;.pmc&quot; files.</p>
<p>Perl has native support for &quot;.pmc&quot; files. It always checks for them, before loading a &quot;.pm&quot; file.</p>
<p>You get the following benefits:</p> <h2>SEE ALSO</h2>
<p>Module::Compile</p> <h2>AUTHORS</h2>
<ul> <li>Ingy döt Net &lt;ingy@cpan.org&gt;</li> <li>Audrey Tang &lt;audreyt@audreyt.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2019. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
