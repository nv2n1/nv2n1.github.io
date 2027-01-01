---
title: "Heap::Elem::StrRev(3)"
name: "heap-elem-strrev"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heap-elem-strrev/"
description: "Heap::Elem::StrRev – Reversed String Heap Elements"
---

<p>Heap::Elem::StrRev – Reversed String Heap Elements</p> <h2>SYNOPSIS</h2>
<pre><code>  use Heap::Elem::StrRev( StrRElem );
  use Heap::Fibonacci;
  my $heap = Heap::Fibonacci-&gt;new;
  my $elem;
  foreach $i ( 'aa'..'bz' ) {
      $elem = StrRElem( $i );
      $heap-&gt;add( $elem );
  }
  while( defined( $elem = $heap-&gt;extract_top ) ) {
      print "Largest is ", $elem-&gt;val, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Heap::Elem::StrRev is used to wrap string values into an element that can be managed on a heap. The top of the heap will have the largest element still remaining. (See Heap::Elem::Str if you want the heap to always return the smallest element.)</p>
<p>The details of the Elem interface are described in Heap::Elem.</p>
<p>The details of using a Heap interface are described in Heap.</p> <h2>AUTHOR</h2>
<p>John Macdonald, john@perlwolf.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2007, O'Reilly &amp; Associates.</p>
<p>This code is distributed under the same copyright terms as perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Heap</b>(3), <b>Heap::Elem</b>(3), <b>Heap::Elem::Str</b>(3).</p>
