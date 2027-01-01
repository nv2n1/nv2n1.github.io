---
title: "Mojo::DynamicMethods(3)"
name: "mojo-dynamicmethods"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-dynamicmethods/"
description: "Mojo::DynamicMethods – Fast dynamic method dispatch"
---

<p>Mojo::DynamicMethods – Fast dynamic method dispatch</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Mojo::Base -base, -signatures;
  use Mojo::DynamicMethods -dispatch;
  sub BUILD_DYNAMIC ($class, $method, $dyn_methods) {
    return sub {...};
  }
  sub add_helper ($self, $name, $cb) {
    Mojo::DynamicMethods::register 'MyClass', $self, $name, $cb;
  }
  package main;
  # Generate methods dynamically (and hide them from "$obj-&gt;can(...)")
  my $obj = MyClass-&gt;new;
  $obj-&gt;add_helper(foo =&gt; sub { warn 'Hello Helper!' });
  $obj-&gt;foo;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::DynamicMethods provides dynamic method dispatch for per-object helper methods without requiring use of &quot;AUTOLOAD&quot;.</p>
<p>To opt your class into dynamic dispatch simply pass the &quot;-dispatch&quot; flag.</p>

<pre>  use Mojo::DynamicMethods -dispatch;
</pre>
<p>And then implement a &quot;BUILD_DYNAMIC&quot; method in your class, making sure that the key you use to lookup methods in $dyn_methods is the same thing you pass as $ref to &quot;register&quot;.</p>

<pre>  sub BUILD_DYNAMIC ($class, $method, $dyn_methods) {
    return sub ($self, @args) {
      my $dynamic = $dyn_methods-&gt;{$self}{$method};
      return $self-&gt;$dynamic(@args) if $dynamic;
      my $package = ref $self;
      croak qq{Can't locate object method &quot;$method&quot; via package &quot;$package&quot;};
    };
  }
</pre>
<p>Note that this module will summon <b>Cthulhu</b>, use it at your own risk!</p> <h2>FUNCTIONS</h2>
<p>Mojo::DynamicMethods implements the following functions.</p> <h3>register</h3>
<pre>  Mojo::DynamicMethods::register $class, $ref, $name, $cb;
</pre>
<p>Registers the method $name as eligible for dynamic dispatch for $class, and sets $cb to be looked up for $name by reference $ref in a dynamic method constructed by &quot;BUILD_DYNAMIC&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
