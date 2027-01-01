---
title: "Moose::Cookbook::Basics::Company_Subtypes(3)"
name: "moose-cookbook-basics-company_subtypes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-company_subtypes/"
description: "Moose::Cookbook::Basics::Company_Subtypes – Demonstrates the use of subtypes and how to model classes related to companies, people, employees, etc."
---

<p>Moose::Cookbook::Basics::Company_Subtypes – Demonstrates the use of subtypes and how to model classes related to companies, people, employees, etc.</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Address;
  use Moose;
  use Moose::Util::TypeConstraints;
  use Locale::US;
  use Regexp::Common 'zip';
  my $STATES = Locale::US-&gt;new;
  subtype 'USState'
      =&gt; as Str
      =&gt; where {
             (    exists $STATES-&gt;{code2state}{ uc($_) }
               || exists $STATES-&gt;{state2code}{ uc($_) } );
         };
  subtype 'USZipCode'
      =&gt; as Value
      =&gt; where {
             /^$RE{zip}{US}{-extended =&gt; 'allow'}$/;
         };
  has 'street'   =&gt; ( is =&gt; 'rw', isa =&gt; 'Str' );
  has 'city'     =&gt; ( is =&gt; 'rw', isa =&gt; 'Str' );
  has 'state'    =&gt; ( is =&gt; 'rw', isa =&gt; 'USState' );
  has 'zip_code' =&gt; ( is =&gt; 'rw', isa =&gt; 'USZipCode' );
  package Company;
  use Moose;
  use Moose::Util::TypeConstraints;
  has 'name' =&gt; ( is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1 );
  has 'address'   =&gt; ( is =&gt; 'rw', isa =&gt; 'Address' );
  has 'employees' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'ArrayRef[Employee]',
      default =&gt; sub { [] },
  );
  sub BUILD {
      my ( $self, $params ) = @_;
      foreach my $employee ( @{ $self-&gt;employees } ) {
          $employee-&gt;employer($self);
      }
  }
  after 'employees' =&gt; sub {
      my ( $self, $employees ) = @_;
      return unless $employees;
      foreach my $employee ( @$employees ) {
          $employee-&gt;employer($self);
      }
  };
  package Person;
  use Moose;
  has 'first_name' =&gt; ( is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1 );
  has 'last_name'  =&gt; ( is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1 );
  has 'middle_initial' =&gt; (
      is        =&gt; 'rw', isa =&gt; 'Str',
      predicate =&gt; 'has_middle_initial'
  );
  has 'address' =&gt; ( is =&gt; 'rw', isa =&gt; 'Address' );
  sub full_name {
      my $self = shift;
      return $self-&gt;first_name
          . (
          $self-&gt;has_middle_initial
          ? ' ' . $self-&gt;middle_initial . '. '
          : ' '
          ) . $self-&gt;last_name;
  }
  package Employee;
  use Moose;
  extends 'Person';
  has 'title'    =&gt; ( is =&gt; 'rw', isa =&gt; 'Str',     required =&gt; 1 );
  has 'employer' =&gt; ( is =&gt; 'rw', isa =&gt; 'Company', weak_ref =&gt; 1 );
  override 'full_name' =&gt; sub {
      my $self = shift;
      super() . ', ' . $self-&gt;title;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This recipe introduces the &quot;subtype&quot; sugar function from Moose::Util::TypeConstraints. The &quot;subtype&quot; function lets you declaratively create type constraints without building an entire class.</p>
<p>In the recipe we also make use of Locale::US and Regexp::Common to build constraints, showing how constraints can make use of existing CPAN tools for data validation.</p>
<p>Finally, we introduce the &quot;required&quot; attribute option.</p>
<p>In the &quot;Address&quot; class we define two subtypes. The first uses the Locale::US module to check the validity of a state. It accepts either a state abbreviation or full name.</p>
<p>A state will be passed in as a string, so we make our &quot;USState&quot; type a subtype of Moose's builtin &quot;Str&quot; type. This is done using the &quot;as&quot; sugar. The actual constraint is defined using &quot;where&quot;. This function accepts a single subroutine reference. That subroutine will be called with the value to be checked in $_ (1). It is expected to return a true or false value indicating whether the value is valid for the type.</p>
<p>We can now use the &quot;USState&quot; type just like Moose's builtin types:</p>

<pre>  has 'state'    =&gt; ( is =&gt; 'rw', isa =&gt; 'USState' );
</pre>
<p>When the &quot;state&quot; attribute is set, the value is checked against the &quot;USState&quot; constraint. If the value is not valid, an exception will be thrown.</p>
<p>The next &quot;subtype&quot;, &quot;USZipCode&quot;, uses Regexp::Common. Regexp::Common includes a regex for validating US zip codes. We use this constraint for the &quot;zip_code&quot; attribute.</p>

<pre>  subtype 'USZipCode'
      =&gt; as Value
      =&gt; where {
             /^$RE{zip}{US}{-extended =&gt; 'allow'}$/;
         };
</pre>
<p>Using a subtype instead of requiring a class for each type greatly simplifies the code. We don't really need a class for these types, as they're just strings, but we do want to ensure that they're valid.</p>
<p>The type constraints we created are reusable. Type constraints are stored by name in a global registry, which means that we can refer to them in other classes. Because the registry is global, we do recommend that you use some sort of namespacing in real applications, like &quot;MyApp::Type::USState&quot; (just as you would do with class names).</p>
<p>These two subtypes allow us to define a simple &quot;Address&quot; class.</p>
<p>Then we define our &quot;Company&quot; class, which has an address. As we saw in earlier recipes, Moose automatically creates a type constraint for each our classes, so we can use that for the &quot;Company&quot; class's &quot;address&quot; attribute:</p>

<pre>  has 'address'   =&gt; ( is =&gt; 'rw', isa =&gt; 'Address' );
</pre>
<p>A company also needs a name:</p>

<pre>  has 'name' =&gt; ( is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1 );
</pre>
<p>This introduces a new attribute option, &quot;required&quot;. If an attribute is required, then it must be passed to the class's constructor, or an exception will be thrown. It's important to understand that a &quot;required&quot; attribute can still be false or &quot;undef&quot;, if its type constraint allows that.</p>
<p>The next attribute, &quot;employees&quot;, uses a <i>parameterized</i> type constraint:</p>

<pre>  has 'employees' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'ArrayRef[Employee]'
      default =&gt; sub { [] },
  );
</pre>
<p>This constraint says that &quot;employees&quot; must be an array reference where each element of the array is an &quot;Employee&quot; object. It's worth noting that an <i>empty</i> array reference also satisfies this constraint, such as the value given as the default here.</p>
<p>Parameterizable type constraints (or &quot;container types&quot;), such as &quot;ArrayRef[`a]&quot;, can be made more specific with a type parameter. In fact, we can arbitrarily nest these types, producing something like &quot;HashRef[ArrayRef[Int]]&quot;. However, you can also just use the type by itself, so &quot;ArrayRef&quot; is legal. (2)</p>
<p>If you jump down to the definition of the &quot;Employee&quot; class, you will see that it has an &quot;employer&quot; attribute.</p>
<p>When we set the &quot;employees&quot; for a &quot;Company&quot; we want to make sure that each of these employee objects refers back to the right &quot;Company&quot; in its &quot;employer&quot; attribute.</p>
<p>To do that, we need to hook into object construction. Moose lets us do this by writing a &quot;BUILD&quot; method in our class. When your class defines a &quot;BUILD&quot; method, it will be called by the constructor immediately after object construction, but before the object is returned to the caller. Note that all &quot;BUILD&quot; methods in your class hierarchy will be called automatically; there is no need to (and you should not) call the superclass &quot;BUILD&quot; method.</p>
<p>The &quot;Company&quot; class uses the &quot;BUILD&quot; method to ensure that each employee of a company has the proper &quot;Company&quot; object in its &quot;employer&quot; attribute:</p>

<pre>  sub BUILD {
      my ( $self, $params ) = @_;
      foreach my $employee ( @{ $self-&gt;employees } ) {
          $employee-&gt;employer($self);
      }
  }
</pre>
<p>The &quot;BUILD&quot; method is executed after type constraints are checked, so it is safe to assume that if &quot;$self-&gt;employees&quot; has a value, it will be an array reference, and that the elements of that array reference will be &quot;Employee&quot; objects.</p>
<p>We also want to make sure that whenever the &quot;employees&quot; attribute for a &quot;Company&quot; is changed, we also update the &quot;employer&quot; for each employee.</p>
<p>To do this we can use an &quot;after&quot; modifier:</p>

<pre>  after 'employees' =&gt; sub {
      my ( $self, $employees ) = @_;
      return unless $employees;
      foreach my $employee ( @$employees ) {
          $employee-&gt;employer($self);
      }
  };
</pre>
<p>Again, as with the &quot;BUILD&quot; method, we know that the type constraint check has already happened, so we know that if $employees is defined it will contain an array reference of &quot;Employee&quot; objects.</p>
<p>Note that &quot;employees&quot; is a read/write accessor, so we must return early if it's called as a reader.</p>
<p>The <b>Person</b> class does not really demonstrate anything new. It has several &quot;required&quot; attributes. It also has a &quot;predicate&quot; method, which we first used in Moose::Cookbook::Basics::BinaryTree_AttributeFeatures.</p>
<p>The only new feature in the &quot;Employee&quot; class is the &quot;override&quot; method modifier:</p>

<pre>  override 'full_name' =&gt; sub {
      my $self = shift;
      super() . ', ' . $self-&gt;title;
  };
</pre>
<p>This is just a sugary alternative to Perl's built in &quot;SUPER::&quot; feature. However, there is one difference. You cannot pass any arguments to &quot;super&quot;. Instead, Moose simply passes the same parameters that were passed to the method.</p>
<p>A more detailed example of usage can be found in <i>t/recipes/basics_company_subtypes.t</i>.</p> <h2>CONCLUSION</h2>
<p>This recipe was intentionally longer and more complex. It illustrates how Moose classes can be used together with type constraints, as well as the density of information that you can get out of a small amount of typing when using Moose.</p>
<p>This recipe also introduced the &quot;subtype&quot; function, the &quot;required&quot; attribute, and the &quot;override&quot; method modifier.</p>
<p>We will revisit type constraints in future recipes, and cover type coercion as well.</p> <h2>FOOTNOTES</h2>
<dl> 
<dt>(1)</dt> 
<dd>The value being checked is also passed as the first argument to the &quot;where&quot; block, so it can be accessed as $_[0].</dd> 
<dt>(2)</dt> 
<dd>Note that &quot;ArrayRef[]&quot; will not work. Moose will not parse this as a container type, and instead you will have a new type named &quot;ArrayRef[]&quot;, which doesn't make any sense.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
