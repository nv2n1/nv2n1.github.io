---
title: "Heap(3)"
name: "heap"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heap/"
description: "Heap – Perl extensions for keeping data partially sorted"
---

<p>Heap – Perl extensions for keeping data partially sorted</p> <h2>SYNOPSIS</h2>
<pre><code>  use Heap;
  my $heap = Heap-&gt;new;
  my $elem;
  use Heap::Elem::Num(NumElem);
  foreach $i ( 1..100 ) {
      $elem = NumElem( $i );
      $heap-&gt;add( $elem );
  }
  while( defined( $elem = $heap-&gt;extract_top ) ) {
      print "Smallest is ", $elem-&gt;val, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>The Heap collection of modules provide routines that manage a heap of elements. A heap is a partially sorted structure that is always able to easily extract the smallest of the elements in the structure (or the largest if a reversed compare routine is provided).</p>
<p>If the collection of elements is changing dynamically, the heap has less overhead than keeping the collection fully sorted.</p>
<p>The elements must be objects as described in &quot;Heap::Elem&quot; and all elements inserted into one heap must be mutually compatible - either the same class exactly or else classes that differ only in ways unrelated to the <b>Heap::Elem</b> interface.</p> <h2>METHODS</h2>
<dl> 
<dt>$heap = <b>HeapClass::new()</b>; $heap2 = $heap1-&gt;<b>new()</b>;</dt> 
<dd>Returns a new heap object of the specified (sub-)class. This is often used as a subroutine instead of a method, of course.</dd> 
<dt>$heap-&gt;DESTROY</dt> 
<dd>Ensures that no internal circular data references remain. Some variants of Heap ignore this (they have no such references). Heap users normally need not worry about it, DESTROY is automatically invoked when the heap reference goes out of scope.</dd> 
<dt>$heap-&gt;add($elem)</dt> 
<dd>Add an element to the heap.</dd> 
<dt>$elem = $heap-&gt;top</dt> 
<dd>Return the top element on the heap. It is <b>not</b> removed from the heap but will remain at the top. It will be the smallest element on the heap (unless a reversed cmp function is being used, in which case it will be the largest). Returns <i>undef</i> if the heap is empty. <p>This method used to be called &quot;minimum&quot; instead of &quot;top&quot;. The old name is still supported but is deprecated. (It was confusing to use the method &quot;minimum&quot; to get the maximum value on the heap when a reversed cmp function was used for ordering elements.)</p> </dd> 
<dt>$elem = $heap-&gt;extract_top</dt> 
<dd>Delete the top element from the heap and return it. Returns <i>undef</i> if the heap was empty. <p>This method used to be called &quot;extract_minimum&quot; instead of &quot;extract_top&quot;. The old name is still supported but is deprecated. (It was confusing to use the method &quot;extract_minimum&quot; to get the maximum value on the heap when a reversed cmp function was used for ordering elements.)</p> </dd> 
<dt>$heap1-&gt;absorb($heap2)</dt> 
<dd>Merge all of the elements from <i></i><i>$heap2</i><i></i> into <i></i><i>$heap1</i><i></i>. This will leave <i></i><i>$heap2</i><i></i> empty.</dd> 
<dt>$heap1-&gt;decrease_key($elem)</dt> 
<dd>The element will be moved closed to the top of the heap if it is now smaller than any higher parent elements. The user must have changed the value of <i></i><i>$elem</i><i></i> before <i>decrease_key</i> is called. Only a decrease is permitted. (This is a decrease according to the <i>cmp</i> function - if it is a reversed order comparison, then you are only permitted to increase the value of the element. To be pedantic, you may only use <i>decrease_key</i> if <i></i><i>$elem</i><i>-</i>cmp($elem_original) &lt;= 0&gt; if <i></i><i>$elem_original</i><i></i> were an elem with the value that <i></i><i>$elem</i><i></i> had before it was <i>decreased</i>.)</dd> 
<dt>$elem = $heap-&gt;delete($elem)</dt> 
<dd>The element is removed from the heap (whether it is at the top or not).</dd>
</dl> <h2>AUTHOR</h2>
<p>John Macdonald, john@perlwolf.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2007, O'Reilly &amp; Associates.</p>
<p>This code is distributed under the same copyright terms as perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Heap::Elem</b>(3), <b>Heap::Binary</b>(3), <b>Heap::Binomial</b>(3), <b>Heap::Fibonacci</b>(3).</p>
