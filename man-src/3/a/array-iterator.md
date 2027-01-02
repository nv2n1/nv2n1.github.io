---
title: "Array::Iterator(3)"
name: "array-iterator"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-iterator/"
description: "Array::Iterator – A simple class for iterating over Perl arrays"
---

<p>Array::Iterator – A simple class for iterating over Perl arrays</p> <h2>VERSION</h2>
<p>Version 0.136</p> <h2>SYNOPSIS</h2>
<p>"Array::Iterator" is a Perl module that provides a simple, uni-directional iterator interface for traversing arrays. It allows users to iterate over arrays, array references, or hash references containing an array, offering methods like next, has_next, peek, and current to facilitate controlled access to elements. The iterator maintains an internal pointer, ensuring elements are accessed sequentially without modifying the underlying array. Tt offers a clean, object-oriented approach to iteration, inspired by Java’s Iterator interface. The module is extendable, allowing subclassing for custom behaviour.</p><pre><code>  use Array::Iterator;
  # create an iterator with an array
  my $i = Array::Iterator-&gt;new(1 .. 100);
  # create an iterator with an array reference
  my $i = Array::Iterator-&gt;new(\@array);
  # create an iterator with a hash reference
  my $i = Array::Iterator-&gt;new({ __array__ =&gt; \@array });
  # a base iterator example
  while ($i-&gt;has_next()) {
      if ($i-&gt;peek() &lt; 50) {
          # ... do something because
          # the next element is over 50
      }
      my $current = $i-&gt;next();
      # ... do something with current
  }
  # shortcut style
  my @accumulation;
  push @accumulation =&gt; { item =&gt; $iterator-&gt;next() } while $iterator-&gt;has_next();
  # C++ ish style iterator
  for (my $i = Array::Iterator-&gt;new(@array); $i-&gt;has_next(); $i-&gt;next()) {
    my $current = $i-&gt;current();
    # .. do something with current
  }
  # common perl iterator idiom
  my $current;
  while ($current = $i-&gt;get_next()) {
    # ... do something with $current
  }</code></pre><p>It is not recommended to alter the array during iteration, however no attempt is made to enforce this (although I will if I can find an efficient means of doing so). This class only intends to provide a clear and simple means of generic iteration, nothing more (yet).</p><h3>new (@array | $array_ref | $hash_ref)</h3><p>The constructor can be passed either a plain Perl array, an array reference, or a hash reference (with the array specified as a single key of the hash, __array__). Single-element arrays are not supported by either of the first two calling conventions, since it is not possible to distinguish between an array of a single-element which happens to be an array reference and an array reference of a single element, thus previous versions of the constructor would raise an exception. If you expect to pass arrays to the constructor which may have only a single element, then the array can be passed as the element of a HASH reference, with the key, __array__:</p><pre><code>  my $i = Array::Iterator-&gt;new({ __array__ =&gt; \@array });</code></pre><h3>_current_index</h3><p>An lvalue-ed subroutine that allows access to the iterator's internal pointer. This can be used in a subclass to access the value.</p><h3>_iteratee</h3><p>This returns the item being iterated over, in our case an array.</p><h3>_get_item ($iteratee, $index)</h3><p>This method is used by all other routines to access items. Given the iteratee and an index, it will return the item being stored in the $iteratee at the index of $index.</p><h3>iterated</h3><p>Access to the _iterated status, for subclasses</p><h3>has_next([$n])</h3><p>This method returns a boolean. True (1) if there are still more elements in the iterator, false (0) if there are not.</p><p>Takes an optional positive integer (&gt; 0) that specifies the position you want to check. This allows you to check if there an element at an arbitrary position. Think of it as an ordinal number you want to check:</p><pre><code>  $i-&gt;has_next(2);  # 2nd next element
  $i-&gt;has_next(10); # 10th next element</code></pre><p>Note that has_next(1) is the same as has_next().</p><p>Throws an exception if $n &lt;= 0.</p><h3>hasNext</h3><p>Alternative name for has_next</p><h3>next</h3><p>This method returns the next item in the iterator, be sure to only call this once per iteration as it will advance the index pointer to the next item. If this method is called after all elements have been exhausted, an exception will be thrown.</p><h3>get_next</h3><p>This method returns the next item in the iterator, be sure to only call this once per iteration as it will advance the index pointer to the next item. If this method is called after all elements have been exhausted, it will return undef.</p><p>This method was added to allow for a fairly common Perl iterator idiom of:</p><pre><code>  my $current;
  while ($current = $i-&gt;get_next()) {
      ...
  }</code></pre><p>In this, the loop terminates once $current is assigned to a false value. The only problem with this idiom for me is that it does not allow for undefined or false values in the iterator. Of course, if this fits your data, then there is no problem. Otherwise I would recommend the "has_next"/"next" idiom instead.</p><h3>getNext</h3><p>Alternative name for get_next</p><h3>peek([$n])</h3><p>This method can be used to peek ahead at the next item in the iterator. It is non-destructive, meaning it does not advance the internal pointer. If this method is called and attempts to reach beyond the bounds of the iterator, it will return undef.</p><p>Takes an optional positive integer (&gt; 0) that specifies how far ahead you want to peek:</p><pre><code>  $i-&gt;peek(2);  # gives you 2nd next element
  $i-&gt;peek(10); # gives you 10th next element</code></pre><p>Note that peek(1) is the same as peek().</p><p>Throws an exception if $n &lt;= 0.</p><p>NOTE: Before version 0.03 this method would throw an exception if called out of bounds. I decided this was not a good practice, as it made it difficult to be able to peek ahead effectively. This is not the case when calling with an argument that is &lt;= 0 though, as it's clearly a sign of incorrect usage.</p><h3>current</h3><p>This method can be used to get the current item in the iterator. It is non-destructive, meaning that it does not advance the internal pointer. This value will match the last value dispensed by "next" or "get_next".</p><h3>current_index</h3><p>This method can be used to get the current index in the iterator. It is non-destructive, meaning that it does not advance the internal pointer. This value will match the index of the last value dispensed by "next" or "get_next".</p><h3>currentIndex</h3><p>Alternative name for current_index</p><h3>reset</h3><p>Reset index to allow iteration from the start</p><h3>get_length</h3><p>This is a basic accessor for getting the length of the array being iterated over, returns the number of elements in the array.</p><h3>getLength</h3><p>Alternative name for get_length</p><h2>TODO</h2>
<dl> 
<dt>Improve BiDirectional Test suite</dt> 
<dd>I want to test the back-and-forth a little more and make sure they work well with one another.</dd> 
<dt>Other Iterators</dt> 
<dd>Array::Iterator::BiDirectional::Circular, Array::Iterator::Skipable and Array::Iterator::BiDirectional::Skipable are just a few ideas I have had. I am going to hold off for now until I am sure they are actually useful.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module now includes several subclasses of Array::Iterator which add certain behaviors to Array::Iterator, they are:</p>
<dl> 
<dt>&quot;Array::Iterator::BiDirectional&quot;</dt> 
<dd>Adds the ability to move backward and forward through the array.</dd> 
<dt>&quot;Array::Iterator::Circular&quot;</dt> 
<dd>When this iterator reaches the end of its list, it will loop back to the start again.</dd> 
<dt>&quot;Array::Iterator::Reusable&quot;</dt> 
<dd>This iterator can be reset to its beginning and used again.</dd>
</dl>
<p>The Design Patterns book by the Gang of Four, specifically the Iterator pattern.</p>
<p>Some of the interface for this class is based on the Java Iterator interface.</p> <h2>OTHER ITERATOR MODULES</h2>
<p>There are several on CPAN with the word Iterator in them. Most of them are actually iterators included inside other modules, and only really useful within that parent module's context. There are, however, some other modules out there that are just for pure iteration. I have provided a list below of the ones I have found if perhaps you don't happen to like the way I do it.</p>
<dl> 
<dt>Tie::Array::Iterable</dt> 
<dd>This module ties the array, something we do not do. But it also makes an attempt to account for, and allow the array to be changed during iteration. It accomplishes this control because the underlying array is tied. As we all know, tie-ing things can be a performance issue, but if you need what this module provides, then it will likely be an acceptable compromise. Array::Iterator makes no attempt to deal with this mid-iteration manipulation problem. In fact, it is recommended to not alter your array with Array::Iterator, and if possible we will enforce this in later versions.</dd> 
<dt>Data::Iter</dt> 
<dd>This module allows for simple iteration over both hashes and arrays. It does it by importing several functions that can be used to loop over either type (hash or array) in the same way. It is an interesting module, it differs from Array::Iterator in paradigm (Array::Iterator is more OO) and intent.</dd> 
<dt>Class::Iterator</dt> 
<dd>This is essentially a wrapper around a closure-based iterator. This method can be very flexible, but at times is difficult to manage due to the inherent complexity of using closures. I actually was a closure-as-iterator fan for a while but eventually moved away from it in favor of the more plain vanilla means of iteration, like that found Array::Iterator.</dd> 
<dt>Class::Iter</dt> 
<dd>This is part of the Class::Visitor module and is a Visitor and Iterator extension to Class::Template. Array::Iterator is a standalone module that is not associated with others.</dd> 
<dt><b>Data::Iterator::EasyObj</b></dt> 
<dd>Data::Iterator::EasyObj makes your array of arrays into iterator objects. It also can further nest additional data structures including Data::Iterator::EasyObj objects. Array::Iterator is one-dimensional only and does not attempt to do many of the more advanced features of this module.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>Thanks to Hugo Cornelis for pointing out a bug in peek()</dt> 
 
<dt>Thanks to Phillip Moore for providing the patch to allow single element iteration through the hash-ref constructor parameter.</dt> 

</dl> <h2>MAINTAINER</h2>
<p>Nigel Horne, &quot;&lt;njh at nigelhorne.com&gt;&quot;</p>
<p>2025-2026</p> <h2>ORIGINAL AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>ORIGINAL COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>PREVIOUS MAINTAINER</h2>
<p>Maintained 2017 to 2025 PERLANCAR</p> <h2>SUPPORT</h2>
<p>This module is provided as-is without any warranty.</p>
<p>Please report any bugs or feature requests to &quot;bug-array-iterator at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Array-Iterator&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Array::Iterator
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/dist/Array-Iterator&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/NoAuth/Bugs.html?Dist=Array-Iterator&gt;</p> </li> <li>CPAN Testers' Matrix <p>&lt;http://matrix.cpantesters.org/?dist=Array-Iterator&gt;</p> </li> <li>CPAN Testers Dependencies <p>&lt;http://deps.cpantesters.org/?module=Array::Iterator&gt;</p> </li>
</ul> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 24:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Java’s'. Assuming UTF-8</dd>
</dl>
