---
title: "Moose::Cookbook::Basics::Person_BUILDARGSAndBUILD(3)"
name: "moose-cookbook-basics-person_buildargsandbuild"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-person_buildargsandbuild/"
description: "Moose::Cookbook::Basics::Person_BUILDARGSAndBUILD – Using BUILDARGS and BUILD to hook into object construction"
---

<p>Moose::Cookbook::Basics::Person_BUILDARGSAndBUILD – Using BUILDARGS and BUILD to hook into object construction</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Person;
  has 'ssn' =&gt; (
      is        =&gt; 'ro',
      isa       =&gt; 'Str',
      predicate =&gt; 'has_ssn',
  );
  has 'country_of_residence' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'Str',
      default =&gt; 'usa'
  );
  has 'first_name' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Str',
  );
  has 'last_name' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Str',
  );
  around BUILDARGS =&gt; sub {
      my $orig = shift;
      my $class = shift;
      if ( @_ == 1 &amp;&amp; ! ref $_[0] ) {
          return $class-&gt;$orig(ssn =&gt; $_[0]);
      }
      else {
          return $class-&gt;$orig(@_);
      }
  };
  sub BUILD {
      my $self = shift;
      if ( $self-&gt;country_of_residence eq 'usa' ) {
          die 'Cannot create a Person who lives in the USA without an ssn.'
              unless $self-&gt;has_ssn;
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This recipe demonstrates the use of &quot;BUILDARGS&quot; and &quot;BUILD&quot;. By defining these methods, we can hook into the object construction process without overriding &quot;new&quot;.</p>
<p>The &quot;BUILDARGS&quot; method is called <i>before</i> an object has been created. It is called as a class method, and receives all of the parameters passed to the &quot;new&quot; method. It is expected to do something with these arguments and return a hash reference. The keys of the hash must be attribute &quot;init_arg&quot;s.</p>
<p>The primary purpose of &quot;BUILDARGS&quot; is to allow a class to accept something other than named arguments. In the case of our &quot;Person&quot; class, we are allowing it to be called with a single argument, a social security number:</p>

<pre>  my $person = Person-&gt;new('123-45-6789');
</pre>
<p>The key part of our &quot;BUILDARGS&quot; is this conditional:</p>

<pre>      if ( @_ == 1 &amp;&amp; ! ref $_[0] ) {
          return $class-&gt;$orig(ssn =&gt; $_[0]);
      }
</pre>
<p>By default, Moose constructors accept a list of key-value pairs, or a hash reference. We need to make sure that $_[0] is not a reference before assuming it is a social security number.</p>
<p>We call the original &quot;BUILDARGS&quot; method to handle all the other cases. You should always do this in your own &quot;BUILDARGS&quot; methods, since Moose::Object provides its own &quot;BUILDARGS&quot; method that handles hash references and a list of key-value pairs.</p>
<p>The &quot;BUILD&quot; method is called <i>after</i> the object is constructed, but before it is returned to the caller. The &quot;BUILD&quot; method provides an opportunity to check the object state as a whole. This is a good place to put logic that cannot be expressed as a type constraint on a single attribute.</p>
<p>In the &quot;Person&quot; class, we need to check the relationship between two attributes, &quot;ssn&quot; and &quot;country_of_residence&quot;. We throw an exception if the object is not logically consistent.</p> <h2>MORE CONSIDERATIONS</h2>
<p>This recipe is made significantly simpler because all of the attributes are read-only. If the &quot;country_of_residence&quot; attribute were settable, we would need to check that a Person had an &quot;ssn&quot; if the new country was &quot;usa&quot;. This could be done with a &quot;before&quot; modifier.</p> <h2>CONCLUSION</h2>
<p>We have repeatedly discouraged overriding &quot;new&quot; in Moose classes. This recipe shows how you can use &quot;BUILDARGS&quot; and &quot;BUILD&quot; to hook into object construction without overriding &quot;new&quot;.</p>
<p>The &quot;BUILDARGS&quot; method lets us expand on Moose's built-in parameter handling for constructors. The &quot;BUILD&quot; method lets us implement logical constraints across the whole object after it is created.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
