---
title: "MooseX::Attribute::ChainedClone(3)"
name: "moosex-attribute-chainedclone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attribute-chainedclone/"
description: "MooseX::Attribute::ChainedClone – Attribute that returns a cloned instance"
---

<p>MooseX::Attribute::ChainedClone – Attribute that returns a cloned instance</p> <h2>VERSION</h2>
<p>version 1.0.3</p> <h2>SYNOPSIS</h2>
<pre><code>  package Test;
  use Moose;
  has debug =&gt; (
      traits =&gt; [ 'ChainedClone' ],
      is =&gt; 'rw',
      isa =&gt; 'Bool',
      default =&gt; 0,
  );
  sub complex_method
  {
      my $self = shift;
    
      #...
    
      print "helper message" if $self-&gt;debug;
    
      #...
  }
  
  sub clone {
      my $self = shift;
      # custom clone code here
      # defaults to:
      return bless { %$self }, ref $self;
  }
  1;</code></pre><p>Which allows for:</p><pre><code>    my $test = Test-&gt;new;
    $test-&gt;debug(1)-&gt;complex_method; # debug enabled
                                     # complex_method is called on a cloned instance
                                     # with debug set to 1
    $test-&gt;complex_method;           # debug is still disabled on $test
    $test-&gt;debug(1); # returns a cloned $test instance with debug set to 1
    $test-&gt;debug;    # returns 0</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::Attribute::ChainedClone is a Moose Trait which allows for method chaining on accessors by returning a cloned instance of $self on write/set operations.</p>
<p>If $self has a &quot;clone&quot; method, this method is invoked to clone the instance. This allows for easy integration with MooseX::Clone or any custom made clone method. If no &quot;clone&quot; method is available, the new instance is build using &quot;bless { %$self }, ref $self&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>Tom Hukins &lt;tom@eborcom.com&gt;</li> <li>Moritz Onken &lt;onken@netcubed.de&gt;</li> <li>David McLaughlin &lt;david@dmclaughlin.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Tom Hukins.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Attribute-Chained&gt; or by email to bug-moosex-attribute-chained at rt.cpan.org.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
