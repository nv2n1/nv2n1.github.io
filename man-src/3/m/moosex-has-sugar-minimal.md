---
title: "MooseX::Has::Sugar::Minimal(3)"
name: "moosex-has-sugar-minimal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-has-sugar-minimal/"
description: "MooseX::Has::Sugar::Minimal – Less Sugary Syntax for moose 'has' fields"
---

<p>MooseX::Has::Sugar::Minimal – Less Sugary Syntax for moose 'has' fields</p> <h2>VERSION</h2>
<p>version 1.000006</p> <h2>SYNOPSIS</h2>
<pre><code>This is a legacy variant of Sugar which only exports "ro" and "rw" functions, the way MooseX::Has::Sugar used to with ":is";
    use MooseX::Types::Moose qw( Str );
    use MooseX::Has::Sugar::Minimal;
    has foo =&gt; (
            isa =&gt; Str,
            is  =&gt; ro,
            required =&gt; 1,
    );
    has bar =&gt; (
            isa =&gt; Str,
            is =&gt; rw,
            lazy_build =&gt; 1,
    );</code></pre><p>All functions are exported by The Sub::Exporter Module.</p><h2>EXPORT GROUPS</h2> <h3>&quot;:default&quot;</h3>
<p>Exports &quot;:is&quot;</p> <h3>&quot;:is&quot;</h3>
<p>Exports &quot;bare&quot;, &quot;ro&quot;, &quot;rw&quot;</p> <h2>EXPORTED FUNCTIONS</h2> <h3>&quot;bare&quot;</h3>
<p>returns &quot;('bare')&quot;</p> <h3>&quot;ro&quot;</h3>
<p>returns &quot;('ro')&quot;</p> <h3>&quot;rw&quot;</h3>
<p>returns &quot;('rw')&quot;</p> <h2>CONFLICTS</h2> <h3>MooseX::Has::Sugar</h3> <h3>MooseX::Has::Sugar::Saccharin</h3>
<p>This module is not intended to be used in conjunction with <br/> ::Sugar or ::Sugar::Saccharin.</p>
<p>We all export &quot;ro&quot; and &quot;rw&quot; in different ways.</p>
<p>If you do however want to use them in conjunction, specific imports must <br/> be done on MooseX::Has::Sugar's side to stop it exporting different <br/> ro/rw. Any of the below should be fine.</p>

<pre>    use MooseX::Has::Sugar::Minimal;
    use MooseX::Has::Sugar qw( :attrs );
    has foo =&gt;( is =&gt; rw , lazy_build );
    use MooseX::Has::Sugar::Minimal;
    use MooseX::Has::Sugar qw( lazy_build );
    has foo =&gt;( is =&gt; rw , lazy_build );
</pre> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
