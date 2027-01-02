---
title: "MooseX::Traits::Pluggable(3)"
name: "moosex-traits-pluggable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-traits-pluggable/"
description: "MooseX::Traits::Pluggable – trait loading and resolution for Moose"
---

<p>MooseX::Traits::Pluggable – trait loading and resolution for Moose</p> <h2>DESCRIPTION</h2>
<p>See MooseX::Traits for usage information.</p>
<p>Use &quot;new_with_traits&quot; to construct an object with a list of traits and &quot;apply_traits&quot; to apply traits to an instance.</p>
<p>Adds support for class precedence search for traits and some extra attributes, described below.</p> <h2>TRAIT SEARCH</h2>
<p>If the value of &quot;_trait_namespace&quot; in MooseX::Traits starts with a &quot;+&quot; the namespace will be considered relative to the &quot;class_precedence_list&quot; (ie. @ISA) of the original class.</p>
<p>Example:</p>

<pre>  package Class1
  use Moose;
  package Class1::Trait::Foo;
  use Moose::Role;
  has 'bar' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; 'Str',
      required =&gt; 1,
  );
  package Class2;
  use parent 'Class1';
  with 'MooseX::Traits';
  has '+_trait_namespace' =&gt; (default =&gt; '+Trait');
  has '+_traits_behave_like_roles' =&gt; (default =&gt; 1);
  package Class2::Trait::Bar;
  use Moose::Role;
  has 'baz' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; 'Str',
      required =&gt; 1,
  );
  package main;
  my $instance = Class2-&gt;new_with_traits(
      traits =&gt; ['Foo', 'Bar'],
      bar =&gt; 'baz',
      baz =&gt; 'quux',
  );
  $instance-&gt;does('Class1::Trait::Foo'); # true
  $instance-&gt;does('Class2::Trait::Bar'); # true
</pre> <h2>NAMESPACE ARRAYS</h2>
<p>You can search multiple namespaces for traits, for example:</p>

<pre>  has '+_trait_namespace' =&gt; (
      default =&gt; sub { [qw/+Trait +Role ExtraNS::Trait/] }
  );
</pre>
<p>Will search in the &quot;class_precedence_list&quot; for &quot;::Trait::TheTrait&quot; and &quot;::Role::TheTrait&quot; and then for &quot;ExtraNS::Trait::TheTrait&quot;.</p> <h2>CORRECT ROLE BEHAVIOR</h2>
<p>By default, a method from a role will override a class method, this however is not the behavior one expects when applying a Moose role using the normal methods.</p>
<p>If you want the behavior to be consistent with Moose roles, then use this configuration attribute in your class:</p>

<pre>  has '+_traits_behave_like_roles' =&gt; (default =&gt; 1);
</pre>
<p>This may or may not become the default in the future, for now you have to ask for it for backward compatibility reasons.</p> <h2>EXTRA ATTRIBUTES</h2> <h3>_original_class_name</h3>
<p>When traits are applied to your class or instance, you get an anonymous class back whose name will be not the same as your original class. So &quot;ref $self&quot; will not be &quot;Class&quot;, but &quot;$self-&gt;_original_class_name&quot; will be.</p> <h3>_traits</h3>
<p>List of the (unresolved) traits applied to the instance.</p> <h3>_resolved_traits</h3>
<p>List of traits applied to the instance resolved to full package names.</p> <h2>SEE ALSO</h2>
<p>MooseX::Traits, MooseX::Object::Pluggable, CatalystX::Component::Traits</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-moosex-traits-pluggable at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MooseX-Traits-Pluggable&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Rafael Kitover &quot;&lt;rkitover@cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Tomas Doran, &quot;&lt;bobtfish@bobtfish.net&gt;&quot; Fitz Elliott, &quot;&lt;fitz.elliott@gmail.com&gt;&quot; Andreas Marienborg, &quot;&lt;andreas.marienborg@gmail.com&gt;&quot; Alexander Hartmaier, &quot;&lt;abraxxa@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2014 by the aforementioned &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
