---
title: "Moose::Manual::Delegation(3)"
name: "moose-manual-delegation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-delegation/"
description: "Moose::Manual::Delegation – Attribute delegation"
---

<p>Moose::Manual::Delegation – Attribute delegation</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>WHAT IS DELEGATION?</h2>
<p>Delegation is a feature that lets you create &quot;proxy&quot; methods that do nothing more than call some other method on an attribute. This lets you simplify a complex set of &quot;has-a&quot; relationships and present a single unified API from one class.</p>
<p>With delegation, consumers of a class don't need to know about all the objects it contains, reducing the amount of API they need to learn.</p>
<p>Delegations are defined as a mapping between one or more methods provided by the &quot;real&quot; class (the delegatee), and a set of corresponding methods in the delegating class. The delegating class can re-use the method names provided by the delegatee or provide its own names.</p>
<p>Delegation is also a great way to wrap an existing class, especially a non-Moose class or one that is somehow hard (or impossible) to subclass.</p> <h2>DEFINING A MAPPING</h2>
<p>Moose offers a number of options for defining a delegation's mapping, ranging from simple to complex.</p>
<p>The simplest form is to simply specify a list of methods:</p>

<pre>  package Website;
  use Moose;
  has 'uri' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'URI',
      handles =&gt; [qw( host path )],
  );
</pre>
<p>Using an arrayref tells Moose to create methods in your class that match the method names in the delegated class.</p>
<p>With this definition, we can call &quot;$website-&gt;host&quot; and it &quot;just works&quot;. Under the hood, Moose will call &quot;$website-&gt;uri-&gt;host&quot; for you. Note that $website is <i>not</i> automatically passed to the &quot;host&quot; method; the invocant is &quot;$website-&gt;uri&quot;.</p>
<p>We can also define a mapping as a hash reference. This allows you to rename methods as part of the mapping:</p>

<pre>  package Website;
  use Moose;
  has 'uri' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'URI',
      handles =&gt; {
          hostname =&gt; 'host',
          path     =&gt; 'path',
      },
  );
</pre>
<p>Using a hash tells Moose to create method names (specified on the left) which invoke the delegated class methods (specified on the right).</p>
<p>In this example, we've created a &quot;$website-&gt;hostname&quot; method, rather than simply using &quot;URI.pm&quot;'s name, &quot;host&quot; in the Website class.</p>
<p>These two mapping forms are the ones you will use most often. The remaining methods are a bit more complex.</p>

<pre>  has 'uri' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'URI',
      handles =&gt; qr/^(?:host|path|query.*)/,
  );
</pre>
<p>This is similar to the array version, except it uses the regex to match against all the methods provided by the delegatee. In order for this to work, you must provide an &quot;isa&quot; parameter for the attribute, and it must be a class. Moose uses this to introspect the delegatee class and determine what methods it provides.</p>
<p>You can use a role name as the value of &quot;handles&quot;:</p>

<pre>  has 'uri' =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'URI',
      handles =&gt; 'HasURI',
  );
</pre>
<p>Moose will introspect the role to determine what methods it provides and create a name-for-name mapping for each of those methods.</p>
<p>Finally, you can provide a sub reference to <i>generate</i> a mapping that behaves like the hash example above. You probably won't need this version often (if ever). See the Moose docs for more details on exactly how this works.</p> <h2>NATIVE DELEGATION</h2>
<p>Native delegations allow you to delegate to standard Perl data structures as if they were objects.</p>

<pre>  has 'queue' =&gt; (
      traits  =&gt; ['Array'],
      isa     =&gt; 'ArrayRef[Item]',
      default =&gt; sub { [ ] },
      handles =&gt; {
          add_item  =&gt; 'push',
          next_item =&gt; 'shift',
      },
  )
</pre>
<p>The &quot;Array&quot; trait in the &quot;traits&quot; parameter tells Moose that you would like to use the set of Array helpers. Moose will then create &quot;add_item&quot; and &quot;next_item&quot; methods that &quot;just work&quot;. Behind the scenes &quot;add_item&quot; is something like</p>

<pre>  sub add_item {
      my ($self, @items) = @_;
      for my $item (@items) {
          $Item_TC-&gt;validate($item);
      }
      push @{ $self-&gt;queue }, @items;
  }
</pre>
<p>For example, you might use Array helpers to add &quot;add_task&quot; and &quot;add_appointment&quot; methods to a Calendar class:</p>

<pre>  has 'tasks' =&gt; (
      traits =&gt; ['Array'],
      isa =&gt; 'ArrayRef[Task]',
      default =&gt; sub { [ ] },
      handles =&gt; {
          add_task  =&gt; 'push',
          next_task =&gt; 'shift',
      },
  );
  has 'appointments' =&gt; (
      traits  =&gt; ['Array'],
      isa =&gt; 'ArrayRef[Appointment]',
      default =&gt; sub { [ ] },
      handles =&gt; {
          add_appointment  =&gt; 'push',
          next_appointment =&gt; 'shift',
      },
  );
</pre>
<p>Which you would call as:</p>

<pre>  $calendar-&gt;add_task( $task_obj );
  $calendar-&gt;add_appointment( $appointment_obj );
</pre>
<p>As mentioned above, each trait provides a number of methods which are summarized below. For more information about each of these provided methods see the documentation for that specific trait.</p>
<p>Moose includes the following traits for native delegation.</p>
<ul> <li>Array <p>The following methods are provided by the native Array trait:</p> <p>count, is_empty, elements, get, pop, push, shift, unshift, splice, first, first_index, grep, map, reduce, sort, sort_in_place, shuffle, uniq, join, set, delete, insert, clear, accessor, natatime, shallow_clone</p> </li> <li>Bool <p>The following methods are provided by the native Bool trait:</p> <p>set, unset, toggle, not</p> </li> <li>Code <p>The following methods are provided by the native Code trait:</p> <p>execute, execute_method</p> </li> <li>Counter <p>The following methods are provided by the native Counter trait:</p> <p>set, inc, dec, reset</p> </li> <li>Hash <p>The following methods are provided by the native Hash trait:</p> <p>get, set, delete, keys, exists, defined, values, kv, elements, clear, count, is_empty, accessor, shallow_clone</p> </li> <li>Number <p>The following methods are provided by the native Number trait:</p> <p>add, sub, mul, div, mod, abs</p> </li> <li>String <p>The following methods are provided by the native String trait:</p> <p>inc, append, prepend, replace, match, chop, chomp, clear, length, substr</p> </li>
</ul> <h2>CURRYING</h2>
<p>Currying allows you to create a method with some pre-set parameters. You can create a curried delegation method:</p>

<pre>    package Spider;
    use Moose;
    has request =&gt; (
        is      =&gt; 'ro'
        isa     =&gt; 'HTTP::Request',
        handles =&gt; {
            set_user_agent =&gt; [ header =&gt; 'UserAgent' ],
        },
    )
</pre>
<p>With this definition, calling &quot;$spider-&gt;set_user_agent('MyClient')&quot; will call &quot;$spider-&gt;request-&gt;header('UserAgent', 'MyClient')&quot; behind the scenes.</p>
<p>Note that with currying, the currying always starts with the first parameter to a method ($_[0]). Any arguments you pass to the delegation come after the curried arguments.</p> <h2>MISSING ATTRIBUTES</h2>
<p>It is perfectly valid to delegate methods to an attribute which is not required or can be undefined. When a delegated method is called, Moose will throw a runtime error if the attribute does not contain an object.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
