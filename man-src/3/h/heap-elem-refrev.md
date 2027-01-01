---
title: "Heap::Elem::RefRev(3)"
name: "heap-elem-refrev"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heap-elem-refrev/"
description: "Heap::Elem::RefRev – Reversed Object Reverence Heap Elements"
---

<p>Heap::Elem::RefRev – Reversed Object Reverence Heap Elements</p> <h2>SYNOPSIS</h2>
<pre><code>  use Heap::Elem::RefRev( RefRElem );
  use Heap::Fibonacci;
  my $heap = Heap::Fibonacci-&gt;new;
  my $elem;
  foreach $i ( 1..100 ) {
      $obj = myObject-&gt;new( $i );
      $elem = RefRElem( $obj );
      $heap-&gt;add( $elem );
  }
  while( defined( $elem = $heap-&gt;extract_top ) ) {
      # assume that myObject object have a method I&lt;printable&gt;
      print "Largest is ", $elem-&gt;val-&gt;printable, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Heap::Elem::RefRev is used to wrap object reference values into an element that can be managed on a heap. Each referenced object must have a method <i>cmp</i> which can compare itself with any of the other objects that have references on the same heap. These comparisons must be consistant with normal arithmetic. The top of the heap will have the largest (according to <i>cmp</i>) element still remaining. (See Heap::Elem::Ref if you want the heap to always return the smallest element.)</p>
<p>The details of the Elem interface are described in Heap::Elem.</p>
<p>The details of using a Heap interface are described in Heap.</p> <h2>AUTHOR</h2>
<p>John Macdonald, john@perlwolf.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2007, O'Reilly &amp; Associates.</p>
<p>This code is distributed under the same copyright terms as perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Heap</b>(3), <b>Heap::Elem</b>(3), <b>Heap::Elem::Ref</b>(3).</p>
