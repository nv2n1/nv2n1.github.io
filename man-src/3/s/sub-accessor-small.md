---
title: "Sub::Accessor::Small(3)"
name: "sub-accessor-small"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-accessor-small/"
description: "Sub::Accessor::Small – small toolkit for generating getter/setter methods"
---

<p>Sub::Accessor::Small – small toolkit for generating getter/setter methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Sub::Accessor::Small;
  use Types::Standard qw( Int );
  
  sub new {
    my $class = shift;
    my $self  = bless \$class, $class;
    my %args  = @_ == 1 ? %{ $_[0] } : @_;
    
    # Simple way to initialize each attribute
    for my $key ( sort keys %args ) {
      $self-&gt;$key( $args{$key} );
    }
    
    return $self;
  }
  
  'Sub::Accessor::Small'-&gt;new(
    package  =&gt; __PACKAGE__,
    name     =&gt; "foo",
    is       =&gt; "rw",
    isa      =&gt; Int,
  )-&gt;install_accessors();
  
  package main;
  
  my $obj = MyClass-&gt;new( foo =&gt; 42 );</code></pre><h2>DESCRIPTION</h2>
<p>This is a small toolkit for generating Moose-like attribute accessors. <b>It does not generate a constructor.</b></p>
<p>It stores attribute values inside-out, but it is designed for Sub::Accessor::Small to be subclassed, making it easy to store attributes in other ways.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Lexical-Accessor&gt;.</p> <h2>SEE ALSO</h2>
<p>Lexical::Accessor.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2020, 2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
