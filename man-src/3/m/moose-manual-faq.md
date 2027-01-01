---
title: "Moose::Manual::FAQ(3)"
name: "moose-manual-faq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-faq/"
description: "Moose::Manual::FAQ – Frequently asked questions about Moose"
---

<p>Moose::Manual::FAQ – Frequently asked questions about Moose</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>FREQUENTLY ASKED QUESTIONS</h2> <h3>Module Stability</h3>
<p><i>Is Moose &quot;production ready&quot;?</i></p>
<p>Yes! Many sites with household names are using Moose to build high-traffic services. Countless others are using Moose in production. See &lt;http://moose.iinteractive.com/about.html#organizations&gt; for a partial list.</p>
<p>As of this writing, Moose is a dependency of several hundred CPAN modules. &lt;https://metacpan.org/requires/module/Moose&gt;</p>
<p><i>Is Moose's API stable?</i></p>
<p>Yes. The sugary API, the one 95% of users will interact with, is <b>very stable</b>. Any changes will be <b>100% backwards compatible</b>.</p>
<p>The meta API is less set in stone. We reserve the right to tweak parts of it to improve efficiency or consistency. This will not be done lightly. We do perform deprecation cycles. We <i>really</i> do not like making ourselves look bad by breaking your code. Submitting test cases is the best way to ensure that your code is not inadvertently broken by refactoring.</p>
<p><i>I heard Moose is slow, is this true?</i></p>
<p>Again, this one is tricky, so Yes <i>and</i> No.</p>
<p>Firstly, <i>nothing</i> in life is free, and some Moose features do cost more than others. It is also the policy of Moose to <b>only charge you</b> <b>for the features you use</b>, and to do our absolute best to not place any extra burdens on the execution of your code for features you are not using. Of course using Moose itself does involve some overhead, but it is mostly compile time. At this point we do have some options available for getting the speed you need.</p>
<p>Currently we provide the option of making your classes immutable as a means of boosting speed. This will mean a slightly larger compile time cost, but the runtime speed increase (especially in object construction) is pretty significant. This can be done with the following code:</p>

<pre>  MyClass-&gt;meta-&gt;make_immutable();
</pre> <h3>Constructors</h3>
<p><i>How do I write custom constructors with Moose?</i></p>
<p>Ideally, you should never write your own &quot;new&quot; method, and should use Moose's other features to handle your specific object construction needs. Here are a few scenarios, and the Moose way to solve them;</p>
<p>If you need to call initialization code post instance construction, then use the &quot;BUILD&quot; method. This feature is taken directly from Perl 6. Every &quot;BUILD&quot; method in your inheritance chain is called (in the correct order) immediately after the instance is constructed. This allows you to ensure that all your superclasses are initialized properly as well. This is the best approach to take (when possible) because it makes subclassing your class much easier.</p>
<p>If you need to affect the constructor's parameters prior to the instance actually being constructed, you have a number of options.</p>
<p>To change the parameter processing as a whole, you can use the &quot;BUILDARGS&quot; method. The default implementation accepts key/value pairs or a hash reference. You can override it to take positional args, or any other format</p>
<p>To change the handling of individual parameters, there are <i>coercions</i> (See the Moose::Cookbook::Basics::HTTP_SubtypesAndCoercion for a complete example and explanation of coercions). With coercions it is possible to morph argument values into the correct expected types. This approach is the most flexible and robust, but does have a slightly higher learning curve.</p>
<p><i>How do I make non-Moose constructors work with Moose?</i></p>
<p>Usually the correct approach to subclassing a non-Moose class is delegation. Moose makes this easy using the &quot;handles&quot; keyword, coercions, and &quot;lazy_build&quot;, so subclassing is often not the ideal route.</p>
<p>That said, if you really need to inherit from a non-Moose class, see Moose::Cookbook::Basics::DateTime_ExtendingNonMooseParent for an example of how to do it, or take a look at &quot;MooseX::NonMoose&quot; in Moose::Manual::MooseX.</p> <h3>Accessors</h3>
<p><i>How do I tell Moose to use get/set accessors?</i></p>
<p>The easiest way to accomplish this is to use the &quot;reader&quot; and &quot;writer&quot; attribute options:</p>

<pre>  has 'bar' =&gt; (
      isa    =&gt; 'Baz',
      reader =&gt; 'get_bar',
      writer =&gt; 'set_bar',
  );
</pre>
<p>Moose will still take advantage of type constraints, triggers, etc. when creating these methods.</p>
<p>If you do not like this much typing, and wish it to be a default for your classes, please see MooseX::FollowPBP. This extension will allow you to write:</p>

<pre>  has 'bar' =&gt; (
      isa =&gt; 'Baz',
      is  =&gt; 'rw',
  );
</pre>
<p>Moose will create separate &quot;get_bar&quot; and &quot;set_bar&quot; methods instead of a single &quot;bar&quot; method.</p>
<p>If you like &quot;bar&quot; and &quot;set_bar&quot;, see MooseX::SemiAffordanceAccessor.</p>
<p>NOTE: This <b>cannot</b> be set globally in Moose, as that would break other classes which are built with Moose. You can still save on typing by defining a new &quot;MyApp::Moose&quot; that exports Moose's sugar and then turns on MooseX::FollowPBP. See Moose::Cookbook::Extending::Mooseish_MooseSugar.</p>
<p><i>How can I inflate/deflate values in accessors?</i></p>
<p>Well, the first question to ask is if you actually need both inflate and deflate.</p>
<p>If you only need to inflate, then we suggest using coercions. Here is some basic sample code for inflating a DateTime object:</p>

<pre>  class_type 'DateTime';
  coerce 'DateTime'
      =&gt; from 'Str'
      =&gt; via { DateTime::Format::MySQL-&gt;parse_datetime($_) };
  has 'timestamp' =&gt; (is =&gt; 'rw', isa =&gt; 'DateTime', coerce =&gt; 1);
</pre>
<p>This creates a custom type for DateTime objects, then attaches a coercion to that type. The &quot;timestamp&quot; attribute is then told to expect a &quot;DateTime&quot; type, and to try to coerce it. When a &quot;Str&quot; type is given to the &quot;timestamp&quot; accessor, it will attempt to coerce the value into a &quot;DateTime&quot; object using the code in found in the &quot;via&quot; block.</p>
<p>For a more comprehensive example of using coercions, see the Moose::Cookbook::Basics::HTTP_SubtypesAndCoercion.</p>
<p>If you need to deflate your attribute's value, the current best practice is to add an &quot;around&quot; modifier to your accessor:</p>

<pre>  # a timestamp which stores as
  # seconds from the epoch
  has 'timestamp' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  around 'timestamp' =&gt; sub {
      my $next = shift;
      my $self = shift;
      return $self-&gt;$next unless @_;
      # assume we get a DateTime object ...
      my $timestamp = shift;
      return $self-&gt;$next( $timestamp-&gt;epoch );
  };
</pre>
<p>It is also possible to do deflation using coercion, but this tends to get quite complex and require many subtypes. An example of this is outside the scope of this document, ask on #moose or send a mail to the list.</p>
<p>Still another option is to write a custom attribute metaclass, which is also outside the scope of this document, but we would be happy to explain it on #moose or the mailing list.</p> <h3>Method Modifiers</h3>
<p><i>How can I affect the values in </i><i>@_</i><i> using </i><i>&quot;before&quot;</i><i>?</i></p>
<p>You can't, actually: &quot;before&quot; only runs before the main method, and it cannot easily affect the method's execution.</p>
<p>You similarly can't use &quot;after&quot; to affect the return value of a method.</p>
<p>We limit &quot;before&quot; and &quot;after&quot; because this lets you write more concise code. You do not have to worry about passing @_ to the original method, or forwarding its return value (being careful to preserve context).</p>
<p>The &quot;around&quot; method modifier has neither of these limitations, but is a little more verbose.</p>
<p>Alternatively, the MooseX::Mangle extension provides the &quot;mangle_args&quot; function, which does allow you to affect @_.</p>
<p><i>Can I use </i><i>&quot;before&quot;</i><i> to stop execution of a method?</i></p>
<p>Yes, but only if you throw an exception. If this is too drastic a measure then we suggest using &quot;around&quot; instead. The &quot;around&quot; method modifier is the only modifier which can gracefully prevent execution of the main method. Here is an example:</p>

<pre>    around 'baz' =&gt; sub {
        my $next = shift;
        my ($self, %options) = @_;
        unless ($options-&gt;{bar} eq 'foo') {
            return 'bar';
        }
        $self-&gt;$next(%options);
    };
</pre>
<p>By choosing not to call the $next method, you can stop the execution of the main method.</p>
<p>Alternatively, the MooseX::Mangle extension provides the &quot;guard&quot; function, which will conditionally prevent execution of the original method.</p>
<p><i>Why can't I see return values in an </i><i>&quot;after&quot;</i><i> modifier?</i></p>
<p>As with the &quot;before&quot; modifier, the &quot;after&quot; modifier is simply called <i>after</i> the main method. It is passed the original contents of @_ and <b>not</b> the return values of the main method.</p>
<p>Again, the arguments are too lengthy as to why this has to be. And as with &quot;before&quot; I recommend using an &quot;around&quot; modifier instead. Here is some sample code:</p>

<pre>  around 'foo' =&gt; sub {
      my $next = shift;
      my ($self, @args) = @_;
      my @rv = $next-&gt;($self, @args);
      # do something silly with the return values
      return reverse @rv;
  };
</pre>
<p>Alternatively, the MooseX::Mangle extension provides the &quot;mangle_return&quot; function, which allows modifying the return values of the original method.</p> <h3>Type Constraints</h3>
<p><i>How can I provide a custom error message for a type constraint?</i></p>
<p>Use the &quot;message&quot; option when building the subtype:</p>

<pre>  subtype 'NaturalLessThanTen'
      =&gt; as 'Natural'
      =&gt; where { $_ &lt; 10 }
      =&gt; message { &quot;This number ($_) is not less than ten!&quot; };
</pre>
<p>This &quot;message&quot; block will be called when a value fails to pass the &quot;NaturalLessThanTen&quot; constraint check.</p>
<p><i>Can I turn off type constraint checking?</i></p>
<p>There's no support for it in the core of Moose yet. This option may come in a future release.</p>
<p>Meanwhile there's a MooseX extension that allows you to do this on a per-attribute basis, and if it doesn't do what you it's easy to write one that fits your use case.</p>
<p><i>My coercions stopped working with recent Moose, why did you break it?</i></p>
<p>Moose 0.76 fixed a case where coercions were being applied even if the original constraint passed. This has caused some edge cases to fail where people were doing something like</p>

<pre>    subtype 'Address', as 'Str';
    coerce 'Address', from 'Str', via { get_address($_) };
</pre>
<p>This is not what they intended, because the type constraint &quot;Address&quot; is too loose in this case. It is saying that all strings are Addresses, which is obviously not the case. The solution is to provide a &quot;where&quot; clause that properly restricts the type constraint:</p>

<pre>    subtype 'Address', as 'Str', where { looks_like_address($_) };
</pre>
<p>This will allow the coercion to apply only to strings that fail to look like an Address.</p> <h3>Roles</h3>
<p><i>Why is BUILD not called for my composed roles?</i></p>
<p>&quot;BUILD&quot; is never called in composed roles. The primary reason is that roles are <b>not</b> order sensitive. Roles are composed in such a way that the order of composition does not matter (for information on the deeper theory of this read the original traits papers here &lt;http://www.iam.unibe.ch/~scg/Research/Traits/&gt;).</p>
<p>Because roles are essentially unordered, it would be impossible to determine the order in which to execute the &quot;BUILD&quot; methods.</p>
<p>As for alternate solutions, there are a couple.</p>
<ul> <li>Using a combination of lazy and default in your attributes to defer initialization (see the Binary Tree example in the cookbook for a good example of lazy/default usage Moose::Cookbook::Basics::BinaryTree_AttributeFeatures)</li> <li>Use attribute triggers, which fire after an attribute is set, to facilitate initialization. These are described in the Moose docs, and examples can be found in the test suite.</li>
</ul>
<p>In general, roles should not <i>require</i> initialization; they should either provide sane defaults or should be documented as needing specific initialization. One such way to &quot;document&quot; this is to have a separate attribute initializer which is required for the role. Here is an example of how to do this:</p>

<pre>  package My::Role;
  use Moose::Role;
  has 'height' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'Int',
      lazy    =&gt; 1,
      default =&gt; sub {
          my $self = shift;
          $self-&gt;init_height;
      }
  );
  requires 'init_height';
</pre>
<p>In this example, the role will not compose successfully unless the class provides a &quot;init_height&quot; method.</p>
<p>If none of those solutions work, then it is possible that a role is not the best tool for the job, and you really should be using classes. Or, at the very least, you should reduce the amount of functionality in your role so that it does not require initialization.</p>
<p><i>What are traits, and how are they different from roles?</i></p>
<p>In Moose, a trait is almost exactly the same thing as a role, except that traits typically register themselves, which allows you to refer to them by a short name (&quot;Big&quot; vs &quot;MyApp::Role::Big&quot;).</p>
<p>In Moose-speak, a <i>Role</i> is usually composed into a <i>class</i> at compile time, whereas a <i>Trait</i> is usually composed into an instance of a class at runtime to add or modify the behavior of <b>just that</b> <b>instance</b>.</p>
<p>Outside the context of Moose, traits and roles generally mean exactly the same thing. The original paper called them traits, but Perl 6 will call them roles.</p>
<p><i>Can an attribute-generated method (e.g. an accessor) satisfy requires?</i></p>
<p>Yes, just be sure to consume the role <i>after</i> declaring your attribute. &quot;Required Attributes&quot; in Moose::Manual::Roles provides an example:</p>

<pre>  package Breakable;
  use Moose::Role;
  requires 'stress';
  package Car;
  use Moose;
  has 'stress' =&gt; ( is  =&gt; 'rw', isa =&gt; 'Int' );
  with 'Breakable';
</pre>
<p>If you mistakenly consume the &quot;Breakable&quot; role before declaring your &quot;stress&quot; attribute, you would see an error like this:</p>

<pre>  'Breakable' requires the method 'stress' to be implemented by 'Car' at...
</pre> <h3>Moose and Subroutine Attributes</h3>
<p><i>Why don't subroutine attributes I inherited from a superclass work?</i></p>
<p>Currently when subclassing a module is done at runtime with the &quot;extends&quot; keyword, but attributes are checked at compile time by Perl. To make attributes work, you must place &quot;extends&quot; in a &quot;BEGIN&quot; block so that the attribute handlers will be available at compile time, like this:</p>

<pre>  BEGIN { extends qw/Foo/ }
</pre>
<p>Note that we're talking about Perl's subroutine attributes here, not Moose attributes:</p>

<pre>  sub foo : Bar(27) { ... }
</pre> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
