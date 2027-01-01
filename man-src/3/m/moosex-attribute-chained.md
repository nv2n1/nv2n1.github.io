---
title: "MooseX::Attribute::Chained(3)"
name: "moosex-attribute-chained"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attribute-chained/"
description: "MooseX::Attribute::Chained – Attribute that returns the instance to allow for chaining"
---

<p>MooseX::Attribute::Chained – Attribute that returns the instance to allow for chaining</p> <h2>VERSION</h2>
<p>version 1.0.3</p> <h2>SYNOPSIS</h2>
<pre><code>  package Test;
  use Moose;
  has debug =&gt; (
      traits =&gt; [ 'Chained' ],
      is =&gt; 'rw',
      isa =&gt; 'Bool',
  );
  sub complex_method
  {
      my $self = shift;
    
      #...
    
      print "helper message" if $self-&gt;debug;
    
      #...
  }
  1;</code></pre><p>Which allows for:</p><pre><code>    my $test = Test-&gt;new;
    $test-&gt;debug(1)-&gt;complex_method;
    $test-&gt;debug(1); # returns $test
    $test-&gt;debug;    # returns 1</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::Attribute::Chained is a Moose Trait which allows for method chaining on accessors by returning $self on write/set operations.</p> <h2>AUTHORS</h2>
<ul> <li>Tom Hukins &lt;tom@eborcom.com&gt;</li> <li>Moritz Onken &lt;onken@netcubed.de&gt;</li> <li>David McLaughlin &lt;david@dmclaughlin.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Tom Hukins.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Attribute-Chained&gt; or by email to bug-moosex-attribute-chained at rt.cpan.org.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
