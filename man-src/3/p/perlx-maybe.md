---
title: "PerlX::Maybe(3)"
name: "perlx-maybe"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlx-maybe/"
description: "PerlX::Maybe – return a pair only if they are both defined"
---

<p>PerlX::Maybe – return a pair only if they are both defined</p> <h2>SYNOPSIS</h2>
<p>You once wrote:</p><pre><code> my $bob = Person-&gt;new(
    defined $name ? (name =&gt; $name) : (),
    defined $age ? (age =&gt; $age) : (),
 );</code></pre><p>Now you can write:</p><pre><code> use PerlX::Maybe;
 
 my $bob = Person-&gt;new(
    maybe name =&gt; $name,
    maybe age  =&gt; $age,
 );</code></pre><h2>DESCRIPTION</h2>
<p>Moose classes (and some other classes) distinguish between an attribute being unset and the attribute being set to undef. Supplying a constructor arguments like this:</p>

<pre> my $bob = Person-&gt;new(
    name =&gt; $name,
    age =&gt; $age,
 );
</pre>
<p>Will result in the &quot;name&quot; and &quot;age&quot; attributes possibly being set to undef (if the corresponding $name and $age variables are not defined), which may violate the Person class' type constraints.</p>
<p>(Note: if you are the <i>author</i> of the class in question, you can solve this using MooseX::UndefTolerant. However, some of us are stuck using non-UndefTolerant classes written by third parties.)</p>
<p>To ensure that the Person constructor does not try to set a name or age at all when they are undefined, ugly looking code like this is often used:</p>

<pre> my $bob = Person-&gt;new(
    defined $name ? (name =&gt; $name) : (),
    defined $age ? (age =&gt; $age) : (),
 );
</pre>
<p>or:</p>

<pre> my $bob = Person-&gt;new(
    (name =&gt; $name) x!!(defined $name),
    (age  =&gt; $age)  x!!(defined $age),
 );
</pre>
<p>A slightly more elegant solution is the &quot;maybe&quot; function.</p> <h3>Functions</h3>
<dl> 
<dt>&quot;maybe $x =&gt; $y, @rest&quot;</dt> 
<dd>This function checks that $x and $y are both defined. If they are, it returns them both as a list; otherwise it returns the empty list. <p>If @rest is provided, it is unconditionally appended to the end of whatever list is returned.</p> <p>The combination of these behaviours allows the following very sugary syntax to &quot;just work&quot;.</p>  <pre> my $bob = Person-&gt;new(
         name      =&gt; $name,
         address   =&gt; $addr,
   maybe phone     =&gt; $tel,
   maybe email     =&gt; $email,
         unique_id =&gt; $id,
 );
    </pre> <p>This function is exported by default.</p> </dd> 
<dt>&quot;provided $condition, $x =&gt; $y, @rest&quot;</dt> 
<dd>Like &quot;maybe&quot; but allows you to use a custom condition expression:  <pre> my $bob = Person-&gt;new(
                             name      =&gt; $name,
                             address   =&gt; $addr,
   provided length($tel),    phone     =&gt; $tel,
   provided $email =~ /\@/,  email     =&gt; $email,
                             unique_id =&gt; $id,
 );
    </pre> <p>This function is not exported by default.</p> </dd> 
<dt>&quot;provided_deref $condition, $r, @rest&quot;</dt> 
<dd>Like &quot;provided&quot; but dereferences the second argument into list context:  <pre> my $bob = Person-&gt;new(
                             name        =&gt; $name,
                             address     =&gt; $addr,
   provided length($tel),    phone       =&gt; $tel,
   provided $email =~ /\@/,  email       =&gt; $email,
   provided_deref $employee, sub {
                             employee_id =&gt; $employee-&gt;employee_id,
                       maybe department  =&gt; $employee-&gt;department,
                           },
                             unique_id   =&gt; $id,
 );
    </pre> <p>The second argument may be a HASH or ARRAY reference. It may also be a CODE reference, which will be called in list context. If it is a blessed object, it will be treated as if it were a HASH reference (internally it could be another type of reference with overloading). A code reference can be used if evaluation of the second argument should only occur if the condition is met (e.g. to prevent method calls on an uninitialised value).</p> <p>This function is not exported by default.</p> </dd> 
<dt>&quot;provided_deref_with_maybe $condition, $r, @rest&quot;</dt> 
<dd>Like &quot;provide_deref&quot; but will perform &quot;maybe&quot; on each key-value pair in the dereferenced values.  <pre> my $bob = Person-&gt;new(
                             name        =&gt; $name,
                             address     =&gt; $addr,
   provided length($tel),    phone       =&gt; $tel,
   provided $email =~ /\@/,  email       =&gt; $email,
   provided_deref_with_maybe $employee, $employee,
                             unique_id   =&gt; $id,
 );
    </pre> <p>Also, if the second argument is a blessed object, it will also skip any 'private' attributes (keys starting with an underscore).</p> <p>It not only &quot;just works&quot;, it &quot;DWIM&quot;s!</p> <p>This function is not exported by default.</p> </dd> 
<dt>&quot;PerlX::Maybe::IMPLEMENTATION&quot;</dt> 
<dd>Indicates whether the XS backend PerlX::Maybe::XS was loaded.</dd>
</dl> <h3>XS Backend</h3>
<p>If you install PerlX::Maybe::XS, a faster XS-based implementation will be used instead of the pure Perl functions. My basic benchmarking experiments seem to show this to be around 30% faster.</p>
<p>Currently there are no XS implementations of the &quot;provided_deref&quot; and &quot;provided_deref_with_maybe&quot; functions. Contributions welcome.</p> <h3>Environment</h3>
<p>The environment variable &quot;PERLX_MAYBE_IMPLEMENTATION&quot; may be set to &quot;PP&quot; to prevent the XS backend from loading.</p> <h3>Exporting</h3>
<p>Only &quot;maybe&quot; is exported by default. You can request other functions by name:</p>

<pre>  use PerlX::Maybe &quot;maybe&quot;, &quot;provided&quot;;
</pre>
<p>Or to export everything:</p>

<pre>  use PerlX::Maybe &quot;:all&quot;;
</pre>
<p>If Exporter::Tiny is installed, you can rename imports:</p>

<pre>  use PerlX::Maybe &quot;maybe&quot; =&gt; { -as =&gt; &quot;perhaps&quot; };
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=PerlX-Maybe&gt;.</p> <h2>SEE ALSO</h2>
<p>Syntax::Feature::Maybe, PerlX::Maybe::XS.</p>
<p>MooseX::UndefTolerant, PerlX::Perform, Exporter.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p>
<p>&quot;provided_deref&quot; and &quot;provided_deref_with_maybe&quot; by Theo van Hoesel.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2013, 2018 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
