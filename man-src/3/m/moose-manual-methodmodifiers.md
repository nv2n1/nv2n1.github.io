---
title: "Moose::Manual::MethodModifiers(3)"
name: "moose-manual-methodmodifiers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-methodmodifiers/"
description: "Moose::Manual::MethodModifiers – Moose's method modifiers"
---

<p>Moose::Manual::MethodModifiers – Moose's method modifiers</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>WHAT IS A METHOD MODIFIER?</h2>
<p>Moose provides a feature called &quot;method modifiers&quot;. You can also think of these as &quot;hooks&quot; or &quot;advice&quot;.</p>
<p>It's probably easiest to understand this feature with a few examples:</p>

<pre>  package Example;
  use Moose;
  sub foo {
      print &quot;    foo\n&quot;;
  }
  before 'foo' =&gt; sub { print &quot;about to call foo\n&quot;; };
  after 'foo'  =&gt; sub { print &quot;just called foo\n&quot;; };
  around 'foo' =&gt; sub {
      my $orig = shift;
      my $self = shift;
      print &quot;  I'm around foo\n&quot;;
      $self-&gt;$orig(@_);
      print &quot;  I'm still around foo\n&quot;;
  };
</pre>
<p>Now if I call &quot;Example-&gt;new-&gt;foo&quot; I'll get the following output:</p>

<pre>  about to call foo
    I'm around foo
      foo
    I'm still around foo
  just called foo
</pre>
<p>You probably could have figured that out from the names &quot;before&quot;, &quot;after&quot;, and &quot;around&quot;.</p>
<p>Also, as you can see, the before modifiers come before around modifiers, and after modifiers come last.</p>
<p>When there are multiple modifiers of the same type, the before and around modifiers run from the last added to the first, and after modifiers run from first added to last:</p>

<pre>   before 2
    before 1
     around 2
      around 1
       primary
      around 1
     around 2
    after 1
   after 2
</pre> <h2>WHY USE THEM?</h2>
<p>Method modifiers have many uses. They are often used in roles to alter the behavior of methods in the classes that consume the role. See Moose::Manual::Roles for more information about roles.</p>
<p>Since modifiers are mostly useful in roles, some of the examples below are a bit artificial. They're intended to give you an idea of how modifiers work, but may not be the most natural usage.</p> <h2>BEFORE, AFTER, AND AROUND</h2>
<p>Method modifiers can be used to add behavior to methods without modifying the definition of those methods.</p> <h3>Before and after Modifiers</h3>
<p>Method modifiers can be used to add behavior to a method that Moose generates for you, such as an attribute accessor:</p>

<pre>  has 'size' =&gt; ( is =&gt; 'rw' );
  before 'size' =&gt; sub {
      my $self = shift;
      if (@_) {
          Carp::cluck('Someone is setting size');
      }
  };
</pre>
<p>Another use for the before modifier would be to do some sort of prechecking on a method call. For example:</p>

<pre>  before 'size' =&gt; sub {
      my $self = shift;
      die 'Cannot set size while the person is growing'
          if @_ &amp;&amp; $self-&gt;is_growing;
  };
</pre>
<p>This lets us implement logical checks that don't make sense as type constraints. In particular, they're useful for defining logical rules about an object's state changes.</p>
<p>Similarly, an after modifier could be used for logging an action that was taken.</p>
<p>Note that the return values of both before and after modifiers are ignored.</p> <h3>Around modifiers</h3>
<p>An around modifier is more powerful than either a before or after modifier. It can modify the arguments being passed to the original method, and you can even decide to simply not call the original method at all. You can also modify the return value with an around modifier.</p>
<p>An around modifier receives the original method as its first argument, <i>then</i> the object, and finally any arguments passed to the method.</p>

<pre>  around 'size' =&gt; sub {
      my $orig = shift;
      my $self = shift;
      return $self-&gt;$orig()
          unless @_;
      my $size = shift;
      $size = $size / 2
          if $self-&gt;likes_small_things();
      return $self-&gt;$orig($size);
  };
</pre> <h3>Wrapping multiple methods at once</h3>
<p>&quot;before&quot;, &quot;after&quot;, and &quot;around&quot; can also modify multiple methods at once. The simplest example of this is passing them as a list:</p>

<pre>  before [qw(foo bar baz)] =&gt; sub {
      warn &quot;something is being called!&quot;;
  };
</pre>
<p>This will add a &quot;before&quot; modifier to each of the &quot;foo&quot;, &quot;bar&quot;, and &quot;baz&quot; methods in the current class, just as though a separate call to &quot;before&quot; was made for each of them. The list can be passed either as a bare list, or as an arrayref. Note that the name of the function being modified isn't passed in in any way; this syntax is only intended for cases where the function being modified doesn't actually matter. If the function name does matter, use something like this:</p>

<pre>  for my $func (qw(foo bar baz)) {
      before $func =&gt; sub {
          warn &quot;$func was called!&quot;;
      };
  }
</pre> <h3>Using regular expressions to select methods to wrap</h3>
<p>In addition, you can specify a regular expression to indicate the methods to wrap, like so:</p>

<pre>  after qr/^command_/ =&gt; sub {
      warn &quot;got a command&quot;;
  };
</pre>
<p>This will match the regular expression against each method name returned by &quot;get_method_list&quot; in Class::MOP::Class, and add a modifier to each one that matches. The same caveats apply as above.</p>
<p>Using regular expressions to determine methods to wrap is quite a bit more powerful than the previous alternatives, but it's also quite a bit more dangerous. Bear in mind that if your regular expression matches certain Perl and Moose reserved method names with a special meaning to Moose or Perl, such as &quot;meta&quot;, &quot;new&quot;, &quot;BUILD&quot;, &quot;DESTROY&quot;, &quot;AUTOLOAD&quot;, etc, this could cause unintended (and hard to debug) problems and is best avoided.</p> <h3>Execution order of method modifiers and inheritance</h3>
<p>When both a superclass and an inheriting class have the same method modifiers, the method modifiers of the inheriting class are wrapped around the method modifiers of the superclass, as the following example illustrates:</p>
<p>Here is the parent class:</p>

<pre>  package Superclass;
  use Moose;
  sub rant { printf &quot;        RANTING!\n&quot; }
  before 'rant' =&gt; sub { printf &quot;    In %s before\n&quot;, __PACKAGE__ };
  after 'rant'  =&gt; sub { printf &quot;    In %s after\n&quot;,  __PACKAGE__ };
  around 'rant' =&gt; sub {
      my $orig = shift;
      my $self = shift;
      printf &quot;      In %s around before calling original\n&quot;, __PACKAGE__;
      $self-&gt;$orig;
      printf &quot;      In %s around after calling original\n&quot;, __PACKAGE__;
  };
  1;
</pre>
<p>And the child class:</p>

<pre>  package Subclass;
  use Moose;
  extends 'Superclass';
  before 'rant' =&gt; sub { printf &quot;In %s before\n&quot;, __PACKAGE__ };
  after 'rant'  =&gt; sub { printf &quot;In %s after\n&quot;,  __PACKAGE__ };
  around 'rant' =&gt; sub {
      my $orig = shift;
      my $self = shift;
      printf &quot;  In %s around before calling original\n&quot;, __PACKAGE__;
      $self-&gt;$orig;
      printf &quot;  In %s around after calling original\n&quot;, __PACKAGE__;
  };
  1;
</pre>
<p>And here's the output when we call the wrapped method (&quot;Child-&gt;rant&quot;):</p>

<pre>  % perl -MSubclass -e 'Subclass-&gt;new-&gt;rant'
  In Subclass before
    In Subclass around before calling original
      In Superclass before
        In Superclass around before calling original
          RANTING!
        In Superclass around after calling original
      In Superclass after
    In Subclass around after calling original
  In Subclass after
</pre> <h2>INNER AND AUGMENT</h2>
<p>Augment and inner are two halves of the same feature. The augment modifier provides a sort of inverted subclassing. You provide part of the implementation in a superclass, and then document that subclasses are expected to provide the rest.</p>
<p>The superclass calls inner(), which then calls the &quot;augment&quot; modifier in the subclass:</p>

<pre>  package Document;
  use Moose;
  sub as_xml {
      my $self = shift;
      my $xml = &quot;&lt;document&gt;\n&quot;;
      $xml .= inner();
      $xml .= &quot;&lt;/document&gt;\n&quot;;
      return $xml;
  }
</pre>
<p>Using inner() in this method makes it possible for one or more subclasses to then augment this method with their own specific implementation:</p>

<pre>  package Report;
  use Moose;
  extends 'Document';
  augment 'as_xml' =&gt; sub {
      my $self = shift;
      my $xml = &quot;  &lt;report&gt;\n&quot;;
      $xml .= inner();
      $xml .= &quot;  &lt;/report&gt;\n&quot;;
      return $xml;
  };
</pre>
<p>When we call &quot;as_xml&quot; on a Report object, we get something like this:</p>

<pre>  &lt;document&gt;
    &lt;report&gt;
    &lt;/report&gt;
  &lt;/document&gt;
</pre>
<p>But we also called inner() in &quot;Report&quot;, so we can continue subclassing and adding more content inside the document:</p>

<pre>  package Report::IncomeAndExpenses;
  use Moose;
  extends 'Report';
  augment 'as_xml' =&gt; sub {
      my $self = shift;
      my $xml = '    &lt;income&gt;' . $self-&gt;income . '&lt;/income&gt;';
      $xml .= &quot;\n&quot;;
      $xml .= '    &lt;expenses&gt;' . $self-&gt;expenses . '&lt;/expenses&gt;';
      $xml .= &quot;\n&quot;;
      $xml .= inner() || q{};
      return $xml;
  };
</pre>
<p>Now our report has some content:</p>

<pre>  &lt;document&gt;
    &lt;report&gt;
      &lt;income&gt;$10&lt;/income&gt;
      &lt;expenses&gt;$8&lt;/expenses&gt;
    &lt;/report&gt;
  &lt;/document&gt;
</pre>
<p>What makes this combination of &quot;augment&quot; and inner() special is that it allows us to have methods which are called from parent (least specific) to child (most specific). This inverts the normal inheritance pattern.</p>
<p>Note that in &quot;Report::IncomeAndExpenses&quot; we call inner() again. If the object is an instance of &quot;Report::IncomeAndExpenses&quot; then this call is a no-op, and just returns false. It's a good idea to always call inner() to allow for future subclassing.</p> <h2>OVERRIDE AND SUPER</h2>
<p>Finally, Moose provides some simple sugar for Perl's built-in method overriding scheme. If you want to override a method from a parent class, you can do this with &quot;override&quot;:</p>

<pre>  package Employee;
  use Moose;
  extends 'Person';
  has 'job_title' =&gt; ( is =&gt; 'rw' );
  override 'display_name' =&gt; sub {
      my $self = shift;
      return super() . q{, } . $self-&gt;job_title();
  };
</pre>
<p>The call to super() is almost the same as calling &quot;$self-&gt;SUPER::display_name&quot;. The difference is that the arguments passed to the superclass's method will always be the same as the ones passed to the method modifier, and cannot be changed.</p>
<p>All arguments passed to super() are ignored, as are any changes made to @_ before super() is called.</p> <h2>SEMI-COLONS</h2>
<p>Because all of these method modifiers are implemented as Perl functions, you must always end the modifier declaration with a semi-colon:</p>

<pre>  after 'foo' =&gt; sub { };
</pre> <h2>EXCEPTIONS AND STACK TRACES</h2>
<p>An exception thrown in a &quot;before&quot; modifier will prevent the method it modifies from being called at all. An exception in an &quot;around&quot; modifier may prevent the modified method from being called, depending on how the &quot;around&quot; modifier is structured. An exception in an &quot;after&quot; modifier obviously cannot prevent the method it wraps from being called.</p>
<p>Both &quot;override&quot; and &quot;augment&quot; are similar to &quot;around&quot; in that they can decide whether or not to call the method they modify before or after throwing an exception.</p>
<p>From the caller's perspective, an exception in a method modifier will look like the method it called threw an exception. However, method modifiers are just standard Perl subroutines. This means that they end up on the stack in stack traces as an additional frame.</p> <h2>CAVEATS</h2>
<p>These method modification features do not work well with multiple inheritance, due to how method resolution is performed in Perl. Experiment with a test program to ensure your class hierarchy works as expected, or more preferably, don't use multiple inheritance (roles can help with this)!</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
