---
title: "Heap::Fibonacci(3)"
name: "heap-fibonacci"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heap-fibonacci/"
description: "Heap::Fibonacci – a fibonacci heap to keep data partially sorted"
---

<p>Heap::Fibonacci – a fibonacci heap to keep data partially sorted</p> <h2>SYNOPSIS</h2>
<pre><code>  use Heap::Fibonacci;
  $heap = Heap::Fibonacci-&gt;new;
  # see Heap(3) for usage</code></pre><h2>DESCRIPTION</h2>
<p>Keeps elements in heap order using a linked list of Fibonacci trees. The <i>heap</i> method of an element is used to store a reference to the node in the list that refers to the element.</p>
<p>See Heap for details on using this module.</p> <h2>AUTHOR</h2>
<p>John Macdonald, john@perlwolf.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2007, O'Reilly &amp; Associates.</p>
<p>This code is distributed under the same copyright terms as perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Heap</b>(3), <b>Heap::Elem</b>(3).</p>
