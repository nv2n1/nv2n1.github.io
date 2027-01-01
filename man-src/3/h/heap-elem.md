---
title: "Heap::Elem(3)"
name: "heap-elem"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heap-elem/"
description: "Heap::Elem – Base class for elements in a Heap"
---

<p>Heap::Elem – Base class for elements in a Heap</p> <h2>SYNOPSIS</h2>
<pre><code>  use Heap::Elem::SomeInheritor;
  use Heap::SomeHeapClass;
  $elem = Heap::Elem::SomeInheritor-&gt;new( $value );
  $heap = Heap::SomeHeapClass-&gt;new;
  $heap-&gt;add($elem);</code></pre><h2>DESCRIPTION</h2>
<p>This is an inheritable class for Heap Elements. It provides the interface documentation and some inheritable methods. Only a child classes can be used - this class is not complete.</p> <h2>METHODS</h2>
<dl> 
<dt>$elem = Heap::Elem::SomeInheritor-&gt;new( [args] );</dt> 
<dd>Creates a new Elem. If there is exactly one arg, the Elem's value will be set to that value. If there is more than one arg provided, the Elem's value will be set to an anonymous hash initialized to the provided args (which must have an even number, of course).</dd> 
<dt>$elem-&gt;heap( $val ); $elem-&gt;heap;</dt> 
<dd>Provides a method for use by the Heap processing routines. If a value argument is provided, it will be saved. The new saved value is always returned. If no value argument is provided, the old saved value is returned. <p>The Heap processing routines use this method to map an element into its internal structure. This is needed to support the Heap methods that affect elements that are not are the top of the heap - <i>decrease_key</i> and <i>delete</i>.</p> <p>The Heap processing routines will ensure that this value is undef when this elem is removed from a heap, and is not undef after it is inserted into a heap. This means that you can check whether an element is currently contained within a heap or not. (It cannot be used to determine which heap an element is contained in, if you have multiple heaps. Keeping that information accurate would make the operation of merging two heaps into a single one take longer - it would have to traverse all of the elements in the merged heap to update them; for Binomial and Fibonacci heaps that would turn an O(1) operation into an O(n) one.)</p> </dd> 
<dt>$elem-&gt;val( $val ); $elem-&gt;val;</dt> 
<dd>Provides a method to get and/or set the value of the element.</dd> 
<dt>$elem1-&gt;cmp($elem2)</dt> 
<dd>A routine to compare two elements. It must return a negative value if this element should go higher on the heap than <i></i><i>$elem2</i><i></i>, 0 if they are equal, or a positive value if this element should go lower on the heap than <i></i><i>$elem2</i><i></i>. Just as with sort, the Perl operators &lt;=&gt; and cmp cause the smaller value to be returned first; similarly you can negate the meaning to reverse the order - causing the heap to always return the largest element instead of the smallest.</dd>
</dl> <h2>INHERITING</h2>
<p>This class can be inherited to provide an object with the ability to be heaped. If the object is implemented as a hash, and if it can deal with a key of <i>heap</i>, leaving it unchanged for use by the heap routines, then the following implemetation will work.</p>

<pre>  package myObject;
  require Exporter;
  @ISA = qw(Heap::Elem);
  sub new {
      my $self = shift;
      my $class = ref($self) || $self;
      my $self = SUPER::new($class);
      # set $self-&gt;{key} = $value;
  }
  sub cmp {
      my $self = shift;
      my $other = shift;
      $self-&gt;{key} cmp $other-&gt;{key};
  }
  # other methods for the rest of myObject's functionality
</pre> <h2>AUTHOR</h2>
<p>John Macdonald, john@perlwolf.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2007, O'Reilly &amp; Associates.</p>
<p>This code is distributed under the same copyright terms as perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Heap</b>(3), <b>Heap::Elem::Num</b>(3), <b>Heap::Elem::NumRev</b>(3), <b>Heap::Elem::Str</b>(3), <b>Heap::Elem::StrRev</b>(3).</p>
