---
title: "MooseX::Has::Sugar::Saccharin(3)"
name: "moosex-has-sugar-saccharin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-has-sugar-saccharin/"
description: "MooseX::Has::Sugar::Saccharin – Experimental sweetness"
---

<p>MooseX::Has::Sugar::Saccharin – Experimental sweetness</p> <h2>VERSION</h2>
<p>version 1.000006</p> <h2>SYNOPSIS</h2>
<p>This is a highly experimental sugaring module. No Guarantees of stability.</p><pre><code>    use MooseX::Types::Moose qw( :all );
    has name   =&gt; rw Str, default { 1 };
    has suffix =&gt; required rw Str;
    has 'suffix', required rw Str;</code></pre><p>Your choice.</p><h2>EXPORT GROUPS</h2> <h3>&quot;:default&quot;</h3>
<p>exports:</p>

<p>&quot;ro&quot;, &quot;rw&quot;, &quot;required&quot;, &quot;lazy&quot;, &quot;lazy_build&quot;, &quot;coerce&quot;, &quot;weak_ref&quot;, &quot;auto_deref&quot;, &quot;bare&quot;, &quot;default&quot;, &quot;init_arg&quot;, &quot;predicate&quot;, &quot;clearer&quot;, &quot;builder&quot;, &quot;trigger&quot;</p> <h2>EXPORTED FUNCTIONS</h2> <h3>&quot;bare&quot;</h3> <h3>&quot;bare&quot; $Type</h3>
<pre>    bare Str
</pre>
<p>equivalent to this</p>

<pre>    is =&gt; 'bare', isa =&gt; Str
</pre> <h3>&quot;ro&quot;</h3> <h3>&quot;ro&quot; $Type</h3>
<pre>    ro Str
</pre>
<p>equivalent to this</p>

<pre>    is =&gt; 'ro', isa =&gt; Str,
</pre> <h3>&quot;rw&quot;</h3> <h3>&quot;rw&quot; $Type</h3>
<pre>    rw Str
</pre>
<p>equivalent to this</p>

<pre>    is =&gt; 'rw', isa =&gt; Str
</pre> <h3>&quot;required&quot;</h3> <h3>&quot;required @rest&quot;</h3>
<p>this</p>

<pre>    required rw Str
</pre>
<p>is equivalent to this</p>

<pre>    required =&gt; 1, is =&gt; 'rw', isa =&gt; Str,
</pre>
<p>this</p>

<pre>    rw Str, required
</pre>
<p>is equivalent to this</p>

<pre>    is =&gt; 'rw', isa =&gt; Str , required =&gt; 1
</pre> <h3>&quot;lazy&quot;</h3> <h3>&quot;lazy @rest&quot;</h3>
<p>like &quot;( lazy =&gt; 1 , @rest )&quot;</p> <h3>&quot;lazy_build&quot;</h3> <h3>&quot;lazy_build @rest&quot;</h3>
<p>like &quot;( lazy_build =&gt; 1, @rest )&quot;</p> <h3>&quot;weak_ref&quot;</h3> <h3>&quot;weak_ref @rest&quot;</h3>
<p>like &quot;( weak_ref =&gt; 1, @rest )&quot;</p> <h3>&quot;coerce&quot;</h3> <h3>&quot;coerce @rest&quot;</h3>
<p>like &quot;( coerce =&gt; 1, @rest )&quot;</p>
<p><i>WARNING:</i></p>
<p>Conflicts with &quot;MooseX::Types's&quot; &quot;coerce&quot; method</p> <h3>&quot;auto_deref&quot;</h3> <h3>&quot;auto_deref @rest&quot;</h3>
<p>like &quot;( auto_deref =&gt; 1, @rest )&quot;</p> <h3>&quot;builder&quot;</h3> <h3>&quot;builder $buildername&quot;</h3>
<pre>    required rw Str, builder '_build_foo'
</pre>
<p>is like</p>

<pre>    builder =&gt; '_build_foo'
</pre> <h3>&quot;predicate&quot;</h3> <h3>&quot;predicate $predicatename&quot;</h3>
<p>see &quot;builder&quot;</p> <h3>&quot;clearer&quot;</h3> <h3>&quot;clearer $clearername&quot;</h3>
<p>see &quot;builder&quot;</p> <h3>&quot;init_arg&quot;</h3> <h3>&quot;init_arg $argname&quot;</h3>
<p>see &quot;builder&quot;</p> <h3>&quot;default&quot;</h3> <h3>&quot;default { $code }&quot;</h3>
<p>Examples:</p>

<pre>    default { 1 }
    default { { } }
    default { [ ] }
    default { $_-&gt;otherfield }
</pre>
<p>$_ is localized as the same value as $_[0] for convenience ( usually $self )</p> <h3>&quot;trigger&quot;</h3> <h3>&quot;trigger { $code }&quot;</h3>
<p>Works exactly like default.</p> <h2>CONFLICTS</h2> <h3>MooseX::Has::Sugar</h3> <h3>MooseX::Has::Sugar::Minimal</h3>
<p>This module is not intended to be used in conjunction with <br/> ::Sugar or ::Sugar::Minimal</p>
<p>We export many of the same symbols and its just not very sensible.</p> <h3>MooseX::Types</h3> <h3>Moose::Util::TypeConstraints</h3>
<p>due to exporting the &quot;coerce&quot; symbol, using us in the same scope as a call to</p>

<pre>    use MooseX::Types ....
</pre>
<p>or <br/> use Moose::Util::TypeConstraints</p>
<p>will result in a symbol collision.</p>
<p>We recommend using and creating proper type libraries instead, ( which will absolve you entirely of the need to use MooseX::Types and MooseX::Has::Sugar(::*)? in the same scope )</p> <h3>Perl 5.010 feature 'switch'</h3>
<p>the keyword 'default' becomes part of Perl in both these cases:</p>

<pre>    use 5.010;
    use feature qw( :switch );
</pre>
<p>As such, we can't have that keyword in that scenario.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
