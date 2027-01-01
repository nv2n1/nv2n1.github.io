---
title: "Moose::Cookbook::Meta::GlobRef_InstanceMetaclass(3)"
name: "moose-cookbook-meta-globref_instancemetaclass"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-meta-globref_instancemetaclass/"
description: "Moose::Cookbook::Meta::GlobRef_InstanceMetaclass – Creating a glob reference meta-instance class"
---

<p>Moose::Cookbook::Meta::GlobRef_InstanceMetaclass – Creating a glob reference meta-instance class</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Meta::Instance;
  use Scalar::Util qw( weaken );
  use Symbol qw( gensym );
  use Moose::Role;
  sub create_instance {
      my $self = shift;
      my $sym = gensym();
      bless $sym, $self-&gt;_class_name;
  }
  sub clone_instance {
      my ( $self, $instance ) = @_;
      my $new_sym = gensym();
      %{*$new_sym} = %{*$instance};
      bless $new_sym, $self-&gt;_class_name;
  }
  sub get_slot_value {
      my ( $self, $instance, $slot_name ) = @_;
      return *$instance-&gt;{$slot_name};
  }
  sub set_slot_value {
      my ( $self, $instance, $slot_name, $value ) = @_;
      *$instance-&gt;{$slot_name} = $value;
  }
  sub deinitialize_slot {
      my ( $self, $instance, $slot_name ) = @_;
      delete *$instance-&gt;{$slot_name};
  }
  sub is_slot_initialized {
      my ( $self, $instance, $slot_name ) = @_;
      exists *$instance-&gt;{$slot_name};
  }
  sub weaken_slot_value {
      my ( $self, $instance, $slot_name ) = @_;
      weaken *$instance-&gt;{$slot_name};
  }
  sub inline_create_instance {
      my ( $self, $class_variable ) = @_;
      return 'do { my $sym = Symbol::gensym(); bless $sym, ' . $class_variable . ' }';
  }
  sub inline_slot_access {
      my ( $self, $instance, $slot_name ) = @_;
      return '*{' . $instance . '}-&gt;{' . $slot_name . '}';
  }
  package MyApp::User;
  use Moose;
  Moose::Util::MetaRole::apply_metaroles(
      for =&gt; __PACKAGE__,
      class_metaroles =&gt; {
          instance =&gt; ['My::Meta::Instance'],
      },
  );
  has 'name' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Str',
  );
  has 'email' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Str',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This recipe shows how to build your own meta-instance. The meta instance is the metaclass that creates object instances and helps manages access to attribute slots.</p>
<p>In this example, we're creating a meta-instance that is based on a glob reference rather than a hash reference. This example is largely based on the Piotr Roszatycki's MooseX::GlobRef module.</p>
<p>Our extension is a role which will be applied to Moose::Meta::Instance, which creates hash reference based objects. We need to override all the methods which make assumptions about the object's data structure.</p>
<p>The first method we override is &quot;create_instance&quot;:</p>

<pre>  sub create_instance {
      my $self = shift;
      my $sym = gensym();
      bless $sym, $self-&gt;_class_name;
  }
</pre>
<p>This returns an glob reference which has been blessed into our meta-instance's associated class.</p>
<p>We also override &quot;clone_instance&quot; to create a new array reference:</p>

<pre>  sub clone_instance {
      my ( $self, $instance ) = @_;
      my $new_sym = gensym();
      %{*$new_sym} = %{*$instance};
      bless $new_sym, $self-&gt;_class_name;
  }
</pre>
<p>After that, we have a series of methods which mediate access to the object's slots (attributes are stored in &quot;slots&quot;). In the default instance class, these expect the object to be a hash reference, but we need to change this to expect a glob reference instead.</p>

<pre>  sub get_slot_value {
      my ( $self, $instance, $slot_name ) = @_;
      *$instance-&gt;{$slot_name};
  }
</pre>
<p>This level of indirection probably makes our instance class <i>slower</i> than the default. However, when attribute access is inlined, this lookup will be cached:</p>

<pre>  sub inline_slot_access {
      my ( $self, $instance, $slot_name ) = @_;
      return '*{' . $instance . '}-&gt;{' . $slot_name . '}';
  }
</pre>
<p>The code snippet that the &quot;inline_slot_access&quot; method returns will get &quot;eval&quot;'d once per attribute.</p>
<p>Finally, we use this meta-instance in our &quot;MyApp::User&quot; class:</p>

<pre>  Moose::Util::MetaRole::apply_metaroles(
      for =&gt; __PACKAGE__,
      class_metaroles =&gt; {
          instance =&gt; ['My::Meta::Instance'],
      },
  );
</pre>
<p>We actually don't recommend the use of Moose::Util::MetaRole directly in your class in most cases. Typically, this would be provided by a Moose::Exporter-based module which handles applying the role for you.</p> <h2>CONCLUSION</h2>
<p>This recipe shows how to create your own meta-instance class. It's unlikely that you'll need to do this yourself, but it's interesting to take a peek at how Moose works under the hood.</p> <h2>SEE ALSO</h2>
<p>There are a few meta-instance class extensions on CPAN:</p>
<ul> <li>MooseX::Singleton <p>This module extends the instance class in order to ensure that the object is a singleton. The instance it uses is still a blessed hash reference.</p> </li> <li>MooseX::GlobRef <p>This module makes the instance a blessed glob reference. This lets you use a handle as an object instance.</p> </li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
