---
title: "Moose::Manual::Roles(3)"
name: "moose-manual-roles"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-roles/"
description: "Moose::Manual::Roles – Roles, an alternative to deep hierarchies and base classes"
---

<p>Moose::Manual::Roles – Roles, an alternative to deep hierarchies and base classes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>WHAT IS A ROLE?</h2>
<p>A role encapsulates some piece of behavior or state that can be shared between classes. It is something that classes <i>do</i>. It is important to understand that <i>roles are not classes</i>. You cannot inherit from a role, and a role cannot be instantiated. We sometimes say that roles are <i>consumed</i>, either by classes or other roles.</p>
<p>Instead, a role is <i>composed</i> into a class. In practical terms, this means that all of the methods, method modifiers, and attributes defined in a role are added directly to (we sometimes say &quot;flattened into&quot;) the class that consumes the role. These attributes and methods then appear as if they were defined in the class itself. A subclass of the consuming class will inherit all of these methods and attributes.</p>
<p>Moose roles are similar to mixins or interfaces in other languages and are based on the original concept of Traits &lt;http://scg.unibe.ch/research/traits/&gt; for the Smalltalk-80 dialect Squeak.</p>
<p>Besides defining their own methods and attributes, roles can also require that the consuming class define certain methods of its own. You could have a role that consisted only of a list of required methods, in which case the role would be very much like a Java interface.</p>
<p>Note that attribute accessors also count as methods for the purposes of satisfying the requirements of a role.</p> <h2>A SIMPLE ROLE</h2>
<p>Creating a role looks a lot like creating a Moose class:</p>

<pre>  package Breakable;
  use Moose::Role;
  has 'is_broken' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Bool',
  );
  sub break {
      my $self = shift;
      print &quot;I broke\n&quot;;
      $self-&gt;is_broken(1);
  }
</pre>
<p>Except for our use of Moose::Role, this looks just like a class definition with Moose. However, this is not a class, and it cannot be instantiated.</p>
<p>Instead, its attributes and methods will be composed into classes which use the role:</p>

<pre>  package Car;
  use Moose;
  with 'Breakable';
  has 'engine' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Engine',
  );
</pre>
<p>The &quot;with&quot; function composes roles into a class. Once that is done, the &quot;Car&quot; class has an &quot;is_broken&quot; attribute and a &quot;break&quot; method. The &quot;Car&quot; class also does('Breakable'):</p>

<pre>  my $car = Car-&gt;new( engine =&gt; Engine-&gt;new );
  print $car-&gt;is_broken ? 'Busted' : 'Still working';
  $car-&gt;break;
  print $car-&gt;is_broken ? 'Busted' : 'Still working';
  $car-&gt;does('Breakable'); # true
</pre>
<p>This prints:</p>

<pre>  Still working
  I broke
  Busted
</pre>
<p>We could use this same role in a &quot;Bone&quot; class:</p>

<pre>  package Bone;
  use Moose;
  with 'Breakable';
  has 'marrow' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Marrow',
  );
</pre>
<p>See also Moose::Cookbook::Roles::Comparable_CodeReuse for an example.</p>
<p>It's possible to compose existing roles into new roles. For example, we can have a &quot;HandleWithCare&quot; class which applies both the &quot;Breakable&quot; and &quot;Package&quot; roles to any class which consumes it:</p>

<pre>  package HandleWithCare;
  use Moose::Role;
  with 'Breakable', 'Package';
</pre> <h2>REQUIRED METHODS</h2>
<p>As mentioned previously, a role can require that consuming classes provide one or more methods. Using our &quot;Breakable&quot; example, let's make it require that consuming classes implement their own &quot;break&quot; methods:</p>

<pre>  package Breakable;
  use Moose::Role;
  requires 'break';
  has 'is_broken' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Bool',
  );
  after 'break' =&gt; sub {
      my $self = shift;
      $self-&gt;is_broken(1);
  };
</pre>
<p>If we try to consume this role in a class that does not have a &quot;break&quot; method, we will get an exception.</p>
<p>You can see that we added a method modifier on &quot;break&quot;. We want classes that consume this role to implement their own logic for breaking, but we make sure that the &quot;is_broken&quot; attribute is always set to true when &quot;break&quot; is called.</p>

<pre>  package Car
  use Moose;
  with 'Breakable';
  has 'engine' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Engine',
  );
  sub break {
      my $self = shift;
      if ( $self-&gt;is_moving ) {
          $self-&gt;stop;
      }
  }
</pre> <h3>Roles Versus Abstract Base Classes</h3>
<p>If you are familiar with the concept of abstract base classes in other languages, you may be tempted to use roles in the same way.</p>
<p>You <i>can</i> define an &quot;interface-only&quot; role, one that contains <i>just</i> a list of required methods.</p>
<p>However, any class which consumes this role must implement all of the required methods, either directly or through inheritance from a parent. You cannot delay the method requirement check so that they can be implemented by future subclasses.</p>
<p>Because the role defines the required methods directly, adding a base class to the mix would not achieve anything. We recommend that you simply consume the interface role in each class which implements that interface.</p> <h2>CONSUMING ROLES</h2>
<p>Roles are consumed using the &quot;with&quot; function.</p>
<p>Most of the time, you should only use one &quot;with&quot;, even if you are consuming multiple roles. If you consume roles using multiple &quot;with&quot; statements Moose cannot detect method conflicts between those roles.</p>
<p>Roles can be consumed by classes or by other roles. When a class consumes a role which in turn consumes other roles, the class gets all of the roles applied at once.</p> <h3>Required Methods Provided by Attributes</h3>
<p>As mentioned before, a role's required method may also be satisfied by an attribute accessor. However, the call to &quot;has&quot; which defines an attribute happens at runtime. This means that you must define the attribute <i>before</i> consuming the role, or else the role will not see the generated accessor. These attributes are Moose Attributes.</p>

<pre>  package Breakable;
  use Moose::Role;
  requires 'stress';
  ########
  package Car;
  use Moose;
  has 'stress' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Int',
  );
  with 'Breakable';
</pre>
<p>In general, we recommend that you always consume roles <i>after</i> declaring all your attributes.</p>
<p>It may also be the case that a class wants to consume two roles where one role has an attribute providing a required method for another. For example:</p>

<pre>  package Breakable;
  use Moose::Role;
  requires 'stress';
  ########
  package Stressable;
  use Moose::Role;
  has 'stress' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Int',
  );
  ########
  package Car;
  use Moose;
  # XXX - this will not work
  with 'Breakable', 'Stressable';
</pre>
<p>However, this won't work. The problem is that the accessor methods created for the &quot;stress&quot; attribute won't be present in the class when the required method checks are done.</p>
<p>There are two possible workarounds. The recommended one is to use &quot;stub&quot; subroutine(s) in the role providing the accessor(s):</p>

<pre>  package Stressable;
  use Moose::Role;
  sub stress;
  has 'stress' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'Int',
  );
</pre>
<p>The &quot;sub stress;&quot; line is called a &quot;forward&quot; declaration in the Perl documentation. It creates what is called a &quot;stub&quot; subroutine, a declaration without a body. This is good enough to satisfy the required method checks done by Moose. The stub will not interfere with the creation of a real subroutine later.</p>
<p>The other alternative is to use two separate calls to &quot;with&quot; in the consuming class:</p>

<pre>  package Car;
  use Moose;
  # Not recommended
  with 'Stressable';
  with 'Breakable';
</pre>
<p>Each &quot;with&quot; is run as it is seen. The first call will consume just the &quot;Stressable&quot; role, which will add the &quot;stress&quot; attribute to the &quot;Car&quot; package, which in turn will create an accessor method named &quot;stress&quot;. Then when the &quot;Breakable&quot; role is consumed, the method it requires already exists.</p>
<p>However, as mentioned earlier, multiple &quot;with&quot; declarations are not recommended, because method conflicts between the roles cannot be seen. In the example above, if both &quot;Stressable&quot; and &quot;Breakable&quot; contained methods of the same name, what would happen is that the version in &quot;Stressable&quot; would <i>silently</i> override the one in &quot;Breakable&quot;.</p> <h2>USING METHOD MODIFIERS</h2>
<p>Method modifiers and roles are a very powerful combination. Often, a role will combine method modifiers and required methods. We already saw one example with our &quot;Breakable&quot; example.</p>
<p>Method modifiers increase the complexity of roles, because they make the role application order relevant. If a class uses multiple roles, each of which modify the same method, those modifiers will be applied in the same order as the roles are used:</p>

<pre>  package MovieCar;
  use Moose;
  extends 'Car';
  with 'Breakable', 'ExplodesOnBreakage';
</pre>
<p>Assuming that the new &quot;ExplodesOnBreakage&quot; role <i>also</i> has an &quot;after&quot; modifier on &quot;break&quot;, the &quot;after&quot; modifiers will run one after the other. The modifier from &quot;Breakable&quot; will run first, then the one from &quot;ExplodesOnBreakage&quot;.</p> <h2>METHOD CONFLICTS</h2>
<p>If a class composes multiple roles, and those roles have methods of the same name, we will have a conflict. In that case, the composing class is required to provide its <i>own</i> method of the same name.</p>

<pre>  package Breakdancer;
  use Moose::Role;
  sub break {
  }
</pre>
<p>If we compose both &quot;Breakable&quot; and &quot;Breakdancer&quot; in a class, we must provide our own &quot;break&quot; method:</p>

<pre>  package FragileDancer;
  use Moose;
  with 'Breakable', 'Breakdancer';
  sub break { ... }
</pre>
<p>A role can be a collection of other roles:</p>

<pre>  package Break::Bundle;
  use Moose::Role;
  with ('Breakable', 'Breakdancer');
</pre>
<p>When a role consumes another a role, the <i>consuming</i> role's methods silently win in any conflict, and the consumed role's methods are simply ignored.</p> <h2>METHOD EXCLUSION AND ALIASING</h2>
<p>If we want our &quot;FragileDancer&quot; class to be able to call the methods from both its roles, we can alias the methods:</p>

<pre>  package FragileDancer;
  use Moose;
  with 'Breakable'   =&gt; { -alias =&gt; { break =&gt; 'break_bone' } },
       'Breakdancer' =&gt; { -alias =&gt; { break =&gt; 'break_dance' } };
</pre>
<p>However, aliasing a method simply makes a <i>copy</i> of the method with the new name. We also need to exclude the original name:</p>

<pre>  with 'Breakable' =&gt; {
      -alias    =&gt; { break =&gt; 'break_bone' },
      -excludes =&gt; 'break',
      },
      'Breakdancer' =&gt; {
      -alias    =&gt; { break =&gt; 'break_dance' },
      -excludes =&gt; 'break',
      };
</pre>
<p>The excludes parameter prevents the &quot;break&quot; method from being composed into the &quot;FragileDancer&quot; class, so we don't have a conflict. This means that &quot;FragileDancer&quot; does not need to implement its own &quot;break&quot; method.</p>
<p>This is useful, but it's worth noting that this breaks the contract implicit in consuming a role. Our &quot;FragileDancer&quot; class does both the &quot;Breakable&quot; and &quot;BreakDancer&quot;, but does not provide a &quot;break&quot; method. If some API expects an object that does one of those roles, it probably expects it to implement that method.</p>
<p>In some use cases we might alias and exclude methods from roles, but then provide a method of the same name in the class itself.</p>
<p>Also see Moose::Cookbook::Roles::Restartable_AdvancedComposition for an example.</p> <h2>OVERLOADING</h2>
<p>When a Moose role uses overloading, that overloading is composed into any classes that consume the role. This includes the setting of the &quot;fallback&quot; value for that role's overloading. Just as with methods and attributes, when a role consumes another role, that other role's overloading settings are applied to the role.</p>
<p>Just as with methods, there can be conflicts with overloading implementations between multiple roles when they are all consumed by a class. If two roles both provide different overloading implementations for a given operator, that is a conflict. If two roles both implement overloading and have different &quot;fallback&quot; values, that is also considered a conflict. These conflicts are detected when multiple roles are being composed into a class together.</p>
<p>When a role consumes another role, the consuming role's overloading fallback and operator implementations silently &quot;win&quot; the conflict.</p> <h2>ROLE EXCLUSION</h2>
<p>A role can say that it cannot be combined with some other role. This should be used with great caution, since it limits the re-usability of the role.</p>

<pre>  package Breakable;
  use Moose::Role;
  excludes 'BreakDancer';
</pre> <h2>ADDING A ROLE TO AN OBJECT INSTANCE</h2>
<p>You may want to add a role to an object instance, rather than to a class. For example, you may want to add debug tracing to one instance of an object while debugging a particular bug. Another use case might be to dynamically change objects based on a user's configuration, as a plugin system.</p>
<p>The best way to do this is to use the apply_all_roles() function from Moose::Util:</p>

<pre>  use Moose::Util qw( apply_all_roles );
  my $car = Car-&gt;new;
  apply_all_roles( $car, 'Breakable' );
</pre>
<p>This function can apply more than one role at a time, and will do so using the normal Moose role combination system. We recommend using this function to apply roles to an object. This is what Moose uses internally when you call &quot;with&quot;.</p> <h3>Handling required attributes for roles.</h3>
<p>Application of some roles will require additional parameters being specified to satisfy them, for example:</p>

<pre>    {
        package Car;
        use Moose;
    }
    {
        package Breakable;
        use Moose::Role;
        has 'breakable_parts' =&gt; ( is =&gt; 'ro', required =&gt; 1 );
    }
    my $car = Car-&gt;new;
    # next line dies with: Attribute (breakable_parts) is required
    apply_all_roles( $car, 'Breakable' );
</pre>
<p>This will require passing the additional parameters at application time as follows:</p>

<pre>    apply_all_roles( $car, 'Breakable' =&gt; {
            rebless_params =&gt; {
                # Parameters to 'Breakable'
                breakable_parts =&gt; [qw( tires wheels windscreen )],
            }
    });
</pre>
<p>Obviously, this interface is better simplified as a method on &quot;Car&quot;:</p>

<pre>    sub make_breakable {
        my ( $self, %params ) = @_;
        apply_all_roles($self, 'Breakable', { rebless_params =&gt; \%params });
    }
    my $car = Car-&gt;new();
    $car-&gt;make_breakable( breakable_parts =&gt; [qw( tires wheels windscreen )] );
</pre> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
