---
title: "Heap::Elem::NumRev(3)"
name: "heap-elem-numrev"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heap-elem-numrev/"
description: "Heap::Elem::NumRev – Reversed Numeric Heap Elements"
---

<p>Heap::Elem::NumRev – Reversed Numeric Heap Elements</p> <h2>SYNOPSIS</h2>
<pre><code>  use Heap::Elem::NumRev( NumRElem );
  use Heap::Fibonacci;
  my $heap = Heap::Fibonacci-&gt;new;
  my $elem;
  foreach $i ( 1..100 ) {
      $elem = NumRElem( $i );
      $heap-&gt;add( $elem );
  }
  while( defined( $elem = $heap-&gt;extract_top ) ) {
      print "Largest is ", $elem-&gt;val, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Heap::Elem::NumRev is used to wrap numeric values into an element that can be managed on a heap. The top of the heap will have the largest element still remaining. (See Heap::Elem::Num if you want the heap to always return the smallest element.)</p>
<p>The details of the Elem interface are described in Heap::Elem.</p>
<p>The details of using a Heap interface are described in Heap.</p> <h2>AUTHOR</h2>
<p>John Macdonald, john@perlwolf.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2007, O'Reilly &amp; Associates.</p>
<p>This code is distributed under the same copyright terms as perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Heap</b>(3), <b>Heap::Elem</b>(3), <b>Heap::Elem::Num</b>(3).</p>
