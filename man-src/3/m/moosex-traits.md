---
title: "MooseX::Traits(3)"
name: "moosex-traits"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-traits/"
description: "MooseX::Traits – Automatically apply roles at object creation time"
---

<p>MooseX::Traits – Automatically apply roles at object creation time</p> <h2>VERSION</h2>
<p>version 0.13</p> <h2>SYNOPSIS</h2>
<p>Given some roles:</p><pre><code>  package Role;
  use Moose::Role;
  has foo =&gt; ( is =&gt; 'ro', isa =&gt; 'Int' required =&gt; 1 );</code></pre><p>And a class:</p><pre><code>  package Class;
  use Moose;
  with 'MooseX::Traits';</code></pre><p>Apply the roles to the class at "new" time:</p><pre><code>  my $class = Class-&gt;with_traits('Role')-&gt;new( foo =&gt; 42 );</code></pre><p>Then use your customized class:</p><pre><code>  $class-&gt;isa('Class'); # true
  $class-&gt;does('Role'); # true
  $class-&gt;foo; # 42</code></pre><h2>DESCRIPTION</h2>
<p>Often you want to create components that can be added to a class arbitrarily. This module makes it easy for the end user to use these components. Instead of requiring the user to create a named class with the desired roles applied, or apply roles to the instance one-by-one, he can just create a new class from yours with &quot;with_traits&quot;, and then instantiate that.</p>
<p>There is also &quot;new_with_traits&quot;, which exists for compatibility reasons. It accepts a &quot;traits&quot; parameter, creates a new class with those traits, and then instantiates it.</p>

<pre>   Class-&gt;new_with_traits( traits =&gt; [qw/Foo Bar/], foo =&gt; 42, bar =&gt; 1 )
</pre>
<p>returns exactly the same object as</p>

<pre>   Class-&gt;with_traits(qw/Foo Bar/)-&gt;new( foo =&gt; 42, bar =&gt; 1 )
</pre>
<p>would. But you can also store the result of &quot;with_traits&quot;, and call other methods:</p>

<pre>   my $c = Class-&gt;with_traits(qw/Foo Bar/);
   $c-&gt;new( foo =&gt; 42 );
   $c-&gt;whatever( foo =&gt; 1234 );
</pre>
<p>And so on.</p> <h2>METHODS</h2>
<dl> 
<dt><b></b><b>$class</b><b>-&gt;with_traits( </b><b>@traits</b><b> )</b></dt> 
<dd>Return a new class with the traits applied. Use like:</dd> 
<dt><b></b><b>$class</b><b>-&gt;new_with_traits(%args, traits =&gt; \@traits)</b></dt> 
<dd>&quot;new_with_traits&quot; can also take a hashref, e.g.:  <pre>  my $instance = $class-&gt;new_with_traits({ traits =&gt; \@traits, foo =&gt; 'bar' });
    </pre> </dd>
</dl> <h2>ATTRIBUTES YOUR CLASS GETS</h2>
<p>This role will add the following attributes to the consuming class.</p> <h3>_trait_namespace</h3>
<p>You can override the value of this attribute with &quot;default&quot; to automatically prepend a namespace to the supplied traits. (This can be overridden by prefixing the trait name with &quot;+&quot;.)</p>
<p>Example:</p>

<pre>  package Another::Trait;
  use Moose::Role;
  has 'bar' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; 'Str',
      required =&gt; 1,
  );
  package Another::Class;
  use Moose;
  with 'MooseX::Traits';
  has '+_trait_namespace' =&gt; ( default =&gt; 'Another' );
  my $instance = Another::Class-&gt;new_with_traits(
      traits =&gt; ['Trait'], # &quot;Another::Trait&quot;, not &quot;Trait&quot;
      bar    =&gt; 'bar',
  );
  $instance-&gt;does('Trait')          # false
  $instance-&gt;does('Another::Trait') # true
  my $instance2 = Another::Class-&gt;new_with_traits(
      traits =&gt; ['+Trait'], # &quot;Trait&quot;, not &quot;Another::Trait&quot;
  );
  $instance2-&gt;does('Trait')          # true
  $instance2-&gt;does('Another::Trait') # false
</pre> <h2>AUTHOR</h2>
<p>Jonathan Rockway &lt;jrockway@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li> <li>Rafael Kitover &lt;rkitover@cpan.org&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Alexander Hartmaier &lt;abraxxa@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Infinity Interactive, Inc. http://www.iinteractive.com.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
