---
title: "Moose::Manual::Construction(3)"
name: "moose-manual-construction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-construction/"
description: "Moose::Manual::Construction – Object construction (and destruction) with Moose"
---

<p>Moose::Manual::Construction – Object construction (and destruction) with Moose</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>WHERE'S THE CONSTRUCTOR?</h2>
<p><b>Do not define a </b><b>new()</b><b> method for your classes!</b></p>
<p>When you &quot;use Moose&quot; in your class, your class becomes a subclass of Moose::Object. The Moose::Object provides a new() method for your class. If you follow our recommendations in Moose::Manual::BestPractices and make your class immutable, then you actually get a class-specific new() method &quot;inlined&quot; in your class.</p> <h2>OBJECT CONSTRUCTION AND ATTRIBUTES</h2>
<p>The Moose-provided constructor accepts a hash or hash reference of named parameters matching your attributes (actually, matching their &quot;init_arg&quot;s). This is just another way in which Moose keeps you from worrying <i>how</i> classes are implemented. Simply define a class and you're ready to start creating objects!</p> <h2>OBJECT CONSTRUCTION HOOKS</h2>
<p>Moose lets you hook into object construction. You can validate an object's state, do logging, customize construction from parameters which do not match your attributes, or maybe allow non-hash(ref) constructor arguments. You can do this by creating &quot;BUILD&quot; and/or &quot;BUILDARGS&quot; methods.</p>
<p>If these methods exist in your class, Moose will arrange for them to be called as part of the object construction process.</p> <h3>BUILDARGS</h3>
<p>The &quot;BUILDARGS&quot; method is called as a class method <i>before</i> an object is created. It will receive all of the arguments that were passed to new() <i>as-is</i>, and is expected to return a hash reference. This hash reference will be used to construct the object, so it should contain keys matching your attributes' names (well, &quot;init_arg&quot;s).</p>
<p>One common use for &quot;BUILDARGS&quot; is to accommodate a non-hash(ref) calling style. For example, we might want to allow our Person class to be called with a single argument of a social security number, &quot;Person-&gt;new($ssn)&quot;.</p>
<p>Without a &quot;BUILDARGS&quot; method, Moose will complain, because it expects a hash or hash reference. We can use the &quot;BUILDARGS&quot; method to accommodate this calling style:</p>

<pre>  around BUILDARGS =&gt; sub {
      my $orig  = shift;
      my $class = shift;
      if ( @_ == 1 &amp;&amp; !ref $_[0] ) {
          return $class-&gt;$orig( ssn =&gt; $_[0] );
      }
      else {
          return $class-&gt;$orig(@_);
      }
  };
</pre>
<p>Note the call to &quot;$class-&gt;$orig&quot;. This will call the default &quot;BUILDARGS&quot; in Moose::Object. This method takes care of distinguishing between a hash reference and a plain hash for you.</p> <h3>BUILD</h3>
<p>The &quot;BUILD&quot; method is called <i>after</i> an object is created. There are several reasons to use a &quot;BUILD&quot; method. One of the most common is to check that the object state is valid. While we can validate individual attributes through the use of types, we can't validate the state of a whole object that way.</p>

<pre>  sub BUILD {
      my $self = shift;
      if ( $self-&gt;country_of_residence eq 'USA' ) {
          die 'All US residents must have an SSN'
              unless $self-&gt;has_ssn;
      }
  }
</pre>
<p>Another use of a &quot;BUILD&quot; method could be for logging or tracking object creation.</p>

<pre>  sub BUILD {
      my $self = shift;
      debug( 'Made a new person - SSN = ', $self-&gt;ssn, );
  }
</pre>
<p>The &quot;BUILD&quot; method is called with the hash reference of the parameters passed to the constructor (after munging by &quot;BUILDARGS&quot;). This gives you a chance to do something with parameters that do not represent object attributes.</p>

<pre>  sub BUILD {
      my $self = shift;
      my $args = shift;
      $self-&gt;add_friend(
          My::User-&gt;new(
              user_id =&gt; $args-&gt;{user_id},
          )
      );
  }
</pre>
<p><i>BUILD and parent classes</i></p>
<p>The interaction between multiple &quot;BUILD&quot; methods in an inheritance hierarchy is different from normal Perl methods. <b>You should never call </b><b>&quot;$self-&gt;SUPER::BUILD&quot;</b>, nor should you ever apply a method modifier to &quot;BUILD&quot;. Roles are an exception to this rule, though: it's completely acceptable to apply a method modifier to &quot;BUILD&quot; in a role; you can even provide an empty &quot;BUILD&quot; subroutine in a role so the role is applicable even to classes without their own &quot;BUILD&quot;.</p>
<p>Moose arranges to have all of the &quot;BUILD&quot; methods in a hierarchy called when an object is constructed, <i>from parents to</i> <i>children</i>. This might be surprising at first, because it reverses the normal order of method inheritance.</p>
<p>The theory behind this is that &quot;BUILD&quot; methods can only be used for increasing specialization of a class's constraints, so it makes sense to call the least specific &quot;BUILD&quot; method first. Also, this is how Perl 6 does it.</p> <h2>OBJECT DESTRUCTION</h2>
<p>Moose provides a hook for object destruction with the &quot;DEMOLISH&quot; method. As with &quot;BUILD&quot;, you should never explicitly call &quot;$self-&gt;SUPER::DEMOLISH&quot;. Moose will arrange for all of the &quot;DEMOLISH&quot; methods in your hierarchy to be called, from most to least specific.</p>
<p>Each &quot;DEMOLISH&quot; method is called with a single argument. This is a boolean value indicating whether or not this method was called as part of the global destruction process (when the Perl interpreter exits).</p>
<p>In most cases, Perl's built-in garbage collection is sufficient, and you won't need to provide a &quot;DEMOLISH&quot; method.</p> <h3>Error Handling During Destruction</h3>
<p>The interaction of object destruction and Perl's global $@ and $? variables can be very confusing.</p>
<p>Moose always localizes $? when an object is being destroyed. This means that if you explicitly call &quot;exit&quot;, that exit code will be preserved even if an object's destructor makes a system call.</p>
<p>Moose also preserves $@ against any &quot;eval&quot; calls that may happen during object destruction. However, if an object's &quot;DEMOLISH&quot; method actually dies, Moose explicitly rethrows that error.</p>
<p>If you do not like this behavior, you will have to provide your own &quot;DESTROY&quot; method and use that instead of the one provided by Moose::Object. You can do this to preserve $@ <i>and</i> capture any errors from object destruction by creating an error stack.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
