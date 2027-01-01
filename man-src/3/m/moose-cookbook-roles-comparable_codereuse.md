---
title: "Moose::Cookbook::Roles::Comparable_CodeReuse(3)"
name: "moose-cookbook-roles-comparable_codereuse"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-roles-comparable_codereuse/"
description: "Moose::Cookbook::Roles::Comparable_CodeReuse – Using roles for code reuse"
---

<p>Moose::Cookbook::Roles::Comparable_CodeReuse – Using roles for code reuse</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Eq;
  use Moose::Role;
  requires 'equal_to';
  sub not_equal_to {
      my ( $self, $other ) = @_;
      not $self-&gt;equal_to($other);
  }
  package Comparable;
  use Moose::Role;
  with 'Eq';
  requires 'compare';
  sub equal_to {
      my ( $self, $other ) = @_;
      $self-&gt;compare($other) == 0;
  }
  sub greater_than {
      my ( $self, $other ) = @_;
      $self-&gt;compare($other) == 1;
  }
  sub less_than {
      my ( $self, $other ) = @_;
      $self-&gt;compare($other) == -1;
  }
  sub greater_than_or_equal_to {
      my ( $self, $other ) = @_;
      $self-&gt;greater_than($other) || $self-&gt;equal_to($other);
  }
  sub less_than_or_equal_to {
      my ( $self, $other ) = @_;
      $self-&gt;less_than($other) || $self-&gt;equal_to($other);
  }
  package Printable;
  use Moose::Role;
  requires 'to_string';
  package US::Currency;
  use Moose;
  with 'Comparable', 'Printable';
  has 'amount' =&gt; ( is =&gt; 'rw', isa =&gt; 'Num', default =&gt; 0 );
  sub compare {
      my ( $self, $other ) = @_;
      $self-&gt;amount &lt;=&gt; $other-&gt;amount;
  }
  sub to_string {
      my $self = shift;
      sprintf '$%0.2f USD' =&gt; $self-&gt;amount;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Roles have two primary purposes: as interfaces, and as a means of code reuse. This recipe demonstrates the latter, with roles that define comparison and display code for objects.</p>
<p>Let's start with &quot;Eq&quot;. First, note that we've replaced &quot;use Moose&quot; with &quot;use Moose::Role&quot;. We also have a new sugar function, &quot;requires&quot;:</p>

<pre>  requires 'equal_to';
</pre>
<p>This says that any class which consumes this role must provide an &quot;equal_to&quot; method. It can provide this method directly, or by consuming some other role.</p>
<p>The &quot;Eq&quot; role defines its &quot;not_equal_to&quot; method in terms of the required &quot;equal_to&quot; method. This lets us minimize the methods that consuming classes must provide.</p>
<p>The next role, &quot;Comparable&quot;, builds on the &quot;Eq&quot; role. We include &quot;Eq&quot; in &quot;Comparable&quot; using &quot;with&quot;, another new sugar function:</p>

<pre>  with 'Eq';
</pre>
<p>The &quot;with&quot; function takes a list of roles to consume. In our example, the &quot;Comparable&quot; role provides the &quot;equal_to&quot; method required by &quot;Eq&quot;. However, it could opt not to, in which case a class that consumed &quot;Comparable&quot; would have to provide its own &quot;equal_to&quot;. In other words, a role can consume another role <i>without</i> providing any required methods.</p>
<p>The &quot;Comparable&quot; role requires a method, &quot;compare&quot;:</p>

<pre>  requires 'compare';
</pre>
<p>The &quot;Comparable&quot; role also provides a number of other methods, all of which ultimately rely on &quot;compare&quot;.</p>

<pre>  sub equal_to {
      my ( $self, $other ) = @_;
      $self-&gt;compare($other) == 0;
  }
  sub greater_than {
      my ( $self, $other ) = @_;
      $self-&gt;compare($other) == 1;
  }
  sub less_than {
      my ( $self, $other ) = @_;
      $self-&gt;compare($other) == -1;
  }
  sub greater_than_or_equal_to {
      my ( $self, $other ) = @_;
      $self-&gt;greater_than($other) || $self-&gt;equal_to($other);
  }
  sub less_than_or_equal_to {
      my ( $self, $other ) = @_;
      $self-&gt;less_than($other) || $self-&gt;equal_to($other);
  }
</pre>
<p>Finally, we define the &quot;Printable&quot; role. This role exists solely to provide an interface. It has no methods, just a list of required methods. In this case, it just requires a &quot;to_string&quot; method.</p>
<p>An interface role is useful because it defines both a method and a <i>name</i>. We know that any class which does this role has a &quot;to_string&quot; method, but we can also assume that this method has the semantics we want. Presumably, in real code we would define those semantics in the documentation for the &quot;Printable&quot; role. (1)</p>
<p>Finally, we have the &quot;US::Currency&quot; class which consumes both the &quot;Comparable&quot; and &quot;Printable&quot; roles.</p>

<pre>  with 'Comparable', 'Printable';
</pre>
<p>It also defines a regular Moose attribute, &quot;amount&quot;:</p>

<pre>  has 'amount' =&gt; ( is =&gt; 'rw', isa =&gt; 'Num', default =&gt; 0 );
</pre>
<p>Finally we see the implementation of the methods required by our roles. We have a &quot;compare&quot; method:</p>

<pre>  sub compare {
      my ( $self, $other ) = @_;
      $self-&gt;amount &lt;=&gt; $other-&gt;amount;
  }
</pre>
<p>By consuming the &quot;Comparable&quot; role and defining this method, we gain the following methods for free: &quot;equal_to&quot;, &quot;greater_than&quot;, &quot;less_than&quot;, &quot;greater_than_or_equal_to&quot; and &quot;less_than_or_equal_to&quot;.</p>
<p>Then we have our &quot;to_string&quot; method:</p>

<pre>  sub to_string {
      my $self = shift;
      sprintf '$%0.2f USD' =&gt; $self-&gt;amount;
  }
</pre> <h2>CONCLUSION</h2>
<p>Roles can be very powerful. They are a great way of encapsulating reusable behavior, as well as communicating (semantic and interface) information about the methods our classes provide.</p> <h2>FOOTNOTES</h2>
<dl> 
<dt>(1)</dt> 
<dd>Consider two classes, &quot;Runner&quot; and &quot;Process&quot;, both of which define a &quot;run&quot; method. If we just require that an object implements a &quot;run&quot; method, we still aren't saying anything about what that method <i>actually does</i>. If we require an object that implements the &quot;Executable&quot; role, we're saying something about semantics.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
