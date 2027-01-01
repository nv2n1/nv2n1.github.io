---
title: "Moose::Meta::Attribute::Native::Trait::Hash(3)"
name: "moose-meta-attribute-native-trait-hash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-attribute-native-trait-hash/"
description: "Moose::Meta::Attribute::Native::Trait::Hash – Helper trait for HashRef attributes"
---

<p>Moose::Meta::Attribute::Native::Trait::Hash – Helper trait for HashRef attributes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Stuff;
  use Moose;
  has 'options' =&gt; (
      traits    =&gt; ['Hash'],
      is        =&gt; 'ro',
      isa       =&gt; 'HashRef[Str]',
      default   =&gt; sub { {} },
      handles   =&gt; {
          set_option     =&gt; 'set',
          get_option     =&gt; 'get',
          has_no_options =&gt; 'is_empty',
          num_options    =&gt; 'count',
          delete_option  =&gt; 'delete',
          option_pairs   =&gt; 'kv',
      },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This trait provides native delegation methods for hash references.</p> <h2>PROVIDED METHODS</h2> <h3>get($key, $key2, $key3...)</h3>
<p>Returns values from the hash.</p>
<p>In list context it returns a list of values in the hash for the given keys. In scalar context it returns the value for the last key specified.</p>
<p>This method requires at least one argument.</p> <h3>set($key =&gt; $value, $key2 =&gt; $value2...)</h3>
<p>Sets the elements in the hash to the given values. It returns the new values set for each key, in the same order as the keys passed to the method.</p>
<p>This method requires at least two arguments, and expects an even number of arguments.</p> <h3>delete($key, $key2, $key3...)</h3>
<p>Removes the elements with the given keys.</p>
<p>In list context it returns a list of values in the hash for the deleted keys. In scalar context it returns the value for the last key specified.</p> <h3>keys</h3>
<p>Returns the list of keys in the hash.</p>
<p>This method does not accept any arguments.</p> <h3>exists($key)</h3>
<p>Returns true if the given key is present in the hash.</p>
<p>This method requires a single argument.</p> <h3>defined($key)</h3>
<p>Returns true if the value of a given key is defined.</p>
<p>This method requires a single argument.</p> <h3>values</h3>
<p>Returns the list of values in the hash.</p>
<p>This method does not accept any arguments.</p> <h3>kv</h3>
<p>Returns the key/value pairs in the hash as an array of array references.</p>

<pre>  for my $pair ( $object-&gt;option_pairs ) {
      print &quot;$pair-&gt;[0] = $pair-&gt;[1]\n&quot;;
  }
</pre>
<p>This method does not accept any arguments.</p> <h3>elements</h3>
<p>In list context, this returns the key/value pairs in the hash.</p>
<p>In scalar context, this returns the count of keys plus values. In other words, it's the same as keys times two.</p>
<p>This method does not accept any arguments.</p> <h3>clear</h3>
<p>Resets the hash to an empty value, like &quot;%hash = ()&quot;.</p>
<p>This method does not accept any arguments.</p> <h3>count</h3>
<p>Returns the number of elements in the hash. Also useful to check for a nonempty hash, because &quot;count&quot; returns a true (nonzero) value if there is something in the hash: &quot;has_options =&gt; 'count'&quot;.</p>
<p>This method does not accept any arguments.</p> <h3>is_empty</h3>
<p>If the hash is populated, returns false. Otherwise, returns true.</p>
<p>This method does not accept any arguments.</p> <h3>accessor($key)</h3> <h3>accessor($key, $value)</h3>
<p>If passed one argument, returns the value of the specified key. If passed two arguments, sets the value of the specified key.</p>
<p>When called as a setter, this method returns the value that was set.</p> <h3>shallow_clone</h3>
<p>This method returns a shallow clone of the hash reference. The return value is a reference to a new hash with the same keys and values. It is <i>shallow</i> because any values that were references in the original will be the <i>same</i> references in the clone.</p> <h3>Why no &quot;each&quot;?</h3>
<p>We have deliberately omitted a method for &quot;each&quot;, due to its stateful interaction with the hash iterator. Using &quot;keys&quot; or &quot;kv&quot; is much safer.</p> <h3>Moose::Meta::Attribute-&gt;meta</h3>
<p>This will return a Class::MOP::Class instance for this class.</p>
<p>It should also be noted that Class::MOP will actually bootstrap this module by installing a number of attribute meta-objects into its metaclass.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
