---
title: "Moose::Cookbook::Meta::PrivateOrPublic_MethodMetaclass(3)"
name: "moose-cookbook-meta-privateorpublic_methodmetaclass"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-meta-privateorpublic_methodmetaclass/"
description: "Moose::Cookbook::Meta::PrivateOrPublic_MethodMetaclass – A method metaclass for marking methods public or private"
---

<p>Moose::Cookbook::Meta::PrivateOrPublic_MethodMetaclass – A method metaclass for marking methods public or private</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Meta::Method::PrivateOrPublic;
  use Moose;
  use Moose::Util::TypeConstraints;
  extends 'Moose::Meta::Method';
  has '_policy' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; enum( [ qw( public private ) ] ),
      default  =&gt; 'public',
      init_arg =&gt; 'policy',
  );
  sub new {
      my $class   = shift;
      my %options = @_;
      my $self = $class-&gt;SUPER::wrap(%options);
      $self-&gt;{_policy} = $options{policy};
      $self-&gt;_add_policy_wrapper;
      return $self;
  }
  sub _add_policy_wrapper {
      my $self = shift;
      return if $self-&gt;is_public;
      my $name      = $self-&gt;name;
      my $package   = $self-&gt;package_name;
      my $real_body = $self-&gt;body;
      my $body = sub {
          die "The $package\::$name method is private"
              unless ( scalar caller() ) eq $package;
          goto &amp;{$real_body};
      };
      $self-&gt;{body} = $body;
  }
  sub is_public  { $_[0]-&gt;_policy eq 'public' }
  sub is_private { $_[0]-&gt;_policy eq 'private' }
  package MyApp::User;
  use Moose;
  has 'password' =&gt; ( is =&gt; 'rw' );
  __PACKAGE__-&gt;meta()-&gt;add_method(
      '_reset_password',
      MyApp::Meta::Method::PrivateOrPublic-&gt;new(
          name         =&gt; '_reset_password',
          package_name =&gt; __PACKAGE__,
          body         =&gt; sub { $_[0]-&gt;password('reset') },
          policy       =&gt; 'private',
      )
  );</code></pre><h2>DESCRIPTION</h2>
<p>This example shows a custom method metaclass that models public versus private methods. If a method is defined as private, it adds a wrapper around the method which dies unless it is called from the class where it was defined.</p>
<p>The way the method is added to the class is rather ugly. If we wanted to make this a real feature, we'd probably want to add some sort of sugar to allow us to declare private methods, but that is beyond the scope of this recipe. See the Extending recipes for more on this topic.</p>
<p>The core of our custom class is the &quot;policy&quot; attribute, and &quot;_add_policy_wrapper&quot; method.</p>
<p>You'll note that we have to explicitly set the &quot;policy&quot; attribute in our constructor:</p>

<pre>      $self-&gt;{_policy} = $options{policy};
</pre>
<p>That is necessary because Moose metaclasses do not use the meta API to create objects. Most Moose classes have a custom &quot;inlined&quot; constructor for speed.</p>
<p>In this particular case, our parent class's constructor is the &quot;wrap&quot; method. We call that to build our object, but it does not include subclass-specific attributes.</p>
<p>The &quot;_add_policy_wrapper&quot; method is where the real work is done. If the method is private, we construct a wrapper around the real subroutine which checks that the caller matches the package in which the subroutine was created.</p>
<p>If they don't match, it dies. If they do match, the real method is called. We use &quot;goto&quot; so that the wrapper does not show up in the call stack.</p>
<p>Finally, we replace the value of &quot;$self-&gt;{body}&quot;. This is another case where we have to do something a bit gross because Moose does not use Moose for its own implementation.</p>
<p>When we pass this method object to the metaclass's &quot;add_method&quot; method, it will take the method body and make it available in the class.</p>
<p>Finally, when we retrieve these methods via the introspection API, we can call the &quot;is_public&quot; and &quot;is_private&quot; methods on them to get more information about the method.</p> <h2>SUMMARY</h2>
<p>A custom method metaclass lets us add both behavior and meta-information to methods. Unfortunately, because the Perl interpreter does not provide easy hooks into method declaration, the API we have for adding these methods is not very pretty.</p>
<p>That can be improved with custom Moose-like sugar, or even by using a tool like Devel::Declare to create full-blown new keywords in Perl.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
