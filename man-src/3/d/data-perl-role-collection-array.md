---
title: "Data::Perl::Role::Collection::Array(3)"
name: "data-perl-role-collection-array"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-role-collection-array/"
description: "Data::Perl::Role::Collection::Array – Wrapping class for Perl's built in array structure."
---

<p>Data::Perl::Role::Collection::Array – Wrapping class for Perl's built in array structure.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/array/;
  my $array = array(1, 2, 3);
  $array-&gt;push(5);
  $array-&gt;grep(sub { $_ &gt; 2 })-&gt;map(sub { $_ ** 2 })-&gt;elements; # (3, 5);</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with an array. All methods that return a list do so via a Data::Perl::Collection::Array object.</p> <h2>PROVIDED METHODS</h2>
<dl> 
<dt><b>new($value, </b><b>$value</b><b>, ....)</b></dt> 
<dd>Constructs a new Data::Perl::Collection::Array object initialized with passed in values, and returns it.</dd> 
<dt><b>count</b></dt> 
<dd>Returns the number of elements in the array.  <pre>  $stuff = Data::Perl::Collection::Array-&gt;new(qw/foo bar baz boo/);
  print $stuff-&gt;count; # prints 4
    </pre> <p>This method does not accept any arguments.</p> </dd> 
<dt><b>is_empty</b></dt> 
<dd>Returns a boolean value that is true when the array has no elements.  <pre>  $stuff-&gt;is_empty ? die &quot;No options!\n&quot; : print &quot;Good boy.\n&quot;;
    </pre> <p>This method does not accept any arguments.</p> </dd> 
<dt><b>elements/all</b></dt> 
<dd>Returns all of the elements of the array as an array (not an array reference).  <pre>  my @options = $stuff-&gt;elements;
  print &quot;@options\n&quot;;    # prints &quot;foo bar baz boo&quot;
    </pre> <p>This method does not accept any arguments.</p> </dd> 
<dt><b>get($index)</b></dt> 
<dd>Returns an element of the array by its index. You can also use negative index numbers, just as with Perl's core array handling.  <pre>  my $option = $stuff-&gt;get(1);
  print &quot;$option\n&quot;;    # prints &quot;bar&quot;
    </pre> <p>If the specified element does not exist, this will return &quot;undef&quot;.</p> <p>This method accepts just one argument.</p> </dd> 
<dt><b>pop</b></dt> 
<dd>Just like Perl's builtin &quot;pop&quot;. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>push($value1, </b><b>$value2</b><b>, value3 ...)</b></dt> 
<dd>Just like Perl's builtin &quot;push&quot;. Returns the number of elements in the new array. <p>This method accepts any number of arguments.</p> </dd> 
<dt><b>shift</b></dt> 
<dd>Just like Perl's builtin &quot;shift&quot;. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>unshift($value1, </b><b>$value2</b><b>, value3 ...)</b></dt> 
<dd>Just like Perl's builtin &quot;unshift&quot;. Returns the number of elements in the new array. <p>This method accepts any number of arguments.</p> </dd> 
<dt><b>splice($offset, </b><b>$length</b><b>, </b><b>@values</b><b>)</b></dt> 
<dd>Just like Perl's builtin &quot;splice&quot;. In scalar context, this returns the last element removed, or &quot;undef&quot; if no elements were removed. In list context, this returns all the elements removed from the array, wrapped in a Collection::Array object. <p>This method requires at least one argument.</p> </dd> 
<dt><b>first( sub { ... } )</b></dt> 
<dd>This method returns the first matching item in the array, just like List::Util's &quot;first&quot; function. The matching is done with a subroutine reference you pass to this method. The subroutine will be called against each element in the array until one matches or all elements have been checked.  <pre>  my $found = $stuff-&gt;find_option( sub {/^b/} );
  print &quot;$found\n&quot;;    # prints &quot;bar&quot;
    </pre> <p>This method requires a single argument.</p> </dd> 
<dt><b>first_index( sub { ... } )</b></dt> 
<dd>This method returns the index of the first matching item in the array, just like List::MoreUtils's &quot;first_index&quot; function. The matching is done with a subroutine reference you pass to this method. The subroutine will be called against each element in the array until one matches or all elements have been checked. <p>This method requires a single argument.</p> </dd> 
<dt><b>grep( sub { ... } )</b></dt> 
<dd>This method returns every element matching a given criteria, just like Perl's core &quot;grep&quot; function. This method requires a subroutine which implements the matching logic. The returned list is provided as a Collection::Array object.  <pre>  my @found = $stuff-&gt;grep( sub {/^b/} );
  print &quot;@found\n&quot;;    # prints &quot;bar baz boo&quot;
    </pre> <p>This method requires a single argument.</p> </dd> 
<dt><b>map( sub { ... } )</b></dt> 
<dd>This method transforms every element in the array and returns a new array, just like Perl's core &quot;map&quot; function. This method requires a subroutine which implements the transformation. The returned list is provided as a Collection::Array object.  <pre>  my @mod_options = $stuff-&gt;map( sub { $_ . &quot;-tag&quot; } );
  print &quot;@mod_options\n&quot;;    # prints &quot;foo-tag bar-tag baz-tag boo-tag&quot;
    </pre> <p>This method requires a single argument.</p> </dd> 
<dt><b>reduce( sub { ... } )</b></dt> 
<dd>This method turns an array into a single value, by passing a function the value so far and the next value in the array, just like List::Util's &quot;reduce&quot; function. The reducing is done with a subroutine reference you pass to this method.  <pre>  my $found = $stuff-&gt;reduce( sub { $_[0] . $_[1] } );
  print &quot;$found\n&quot;;    # prints &quot;foobarbazboo&quot;
    </pre> <p>This method requires a single argument.</p> </dd> 
<dt><b>sort</b></dt> 
 
<dt><b>sort( sub { ... } )</b></dt> 
<dd>Returns the elements of the array in sorted order. <p>You can provide an optional subroutine reference to sort with (as you can with Perl's core &quot;sort&quot; function). However, instead of using $a and $b in this subroutine, you will need to use $_[0] and $_[1]. The returned list is provided as a Collection::Array object.</p>  <pre>  # ascending ASCIIbetical
  my @sorted = $stuff-&gt;sort();
  # Descending alphabetical order
  my @sorted_options = $stuff-&gt;sort( sub { lc $_[1] cmp lc $_[0] } );
  print &quot;@sorted_options\n&quot;;    # prints &quot;foo boo baz bar&quot;
    </pre> <p>This method accepts a single argument.</p> </dd> 
<dt><b>sort_in_place</b></dt> 
 
<dt><b>sort_in_place( sub { ... } )</b></dt> 
<dd>Sorts the array <i>in place</i>, modifying the value of the attribute. <p>You can provide an optional subroutine reference to sort with (as you can with Perl's core &quot;sort&quot; function). However, instead of using $a and $b, you will need to use $_[0] and $_[1] instead. The returned list is provided as a Collection::Array object.</p> <p>This method accepts a single argument.</p> </dd> 
<dt><b>reverse</b></dt> 
<dd>Returns the elements of the array in reversed order. The returned list is provided as a Collection::Array object. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>shuffle</b></dt> 
<dd>Returns the elements of the array in random order, like &quot;shuffle&quot; from List::Util. The returned list is provided as a Collection::Array object. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>uniq</b></dt> 
<dd>Returns the array with all duplicate elements removed, like &quot;uniq&quot; from List::MoreUtils. The returned list is provided as a Collection::Array object. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>head($count)</b></dt> 
<dd>Returns the first $count elements of the array. If $count is greater than the number of elements in the array, the array (without spurious &quot;undef&quot;s) is returned. Negative $count means &quot;all but the last $count elements&quot;. The returned list is provided as a Collection::Array object.</dd> 
<dt><b>tail($count)</b></dt> 
<dd>Returns the last $count elements of the array. If $count is greater than the number of elements in the array, the array (without spurious &quot;undef&quot;s) is returned. Negative $count means &quot;all but the first $count elements&quot;. The returned list is provided as a Collection::Array object.</dd> 
<dt><b>join($str)</b></dt> 
<dd>Joins every element of the array using the separator given as argument, just like Perl's core &quot;join&quot; function.  <pre>  my $joined = $stuff-&gt;join(':');
  print &quot;$joined\n&quot;;    # prints &quot;foo:bar:baz:boo&quot;
    </pre> <p>This method requires a single argument.</p> </dd> 
<dt><b>print($handle, </b><b>$str</b><b>)</b></dt> 
<dd>Prints the output of join($str) to $handle. $handle defaults to STDOUT, and join $str defaults to <b>join()</b>'s default of ','.  <pre>  $joined = $stuff-&gt;print(*STDERR, ';'); # prints foo;bar;baz to STDERR
    </pre> </dd> 
<dt><b>set($index, </b><b>$value</b><b>)</b></dt> 
<dd>Given an index and a value, sets the specified array element's value. <p>This method returns the value at $index after the set.</p> <p>This method requires two arguments.</p> </dd> 
<dt><b>delete($index)</b></dt> 
<dd>Removes the element at the given index from the array. <p>This method returns the deleted value, either as an array or scalar as dependent on splice context semantics. Note that if no value exists, it will</p> <p>return &quot;undef&quot;.</p> <p>This method requires one argument.</p> </dd> 
<dt><b>insert($index, </b><b>$value</b><b>)</b></dt> 
<dd>Inserts a new element into the array at the given index. <p>This method returns the new value at $index, either as an array or scalar as dependent on splice context semantics.</p> <p>This method requires two arguments.</p> </dd> 
<dt><b>clear</b></dt> 
<dd>Empties the entire array, like &quot;@array = ()&quot;. <p>This method does not define a return value.</p> <p>This method does not accept any arguments.</p> </dd> 
<dt><b>accessor($index)</b></dt> 
 
<dt><b>accessor($index, </b><b>$value</b><b>)</b></dt> 
<dd>This method provides a get/set accessor for the array, based on array indexes. If passed one argument, it returns the value at the specified index. If passed two arguments, it sets the value of the specified index. <p>When called as a setter, this method returns the new value at $index.</p> <p>This method accepts one or two arguments.</p> </dd> 
<dt><b>natatime($n)</b></dt> 
 
<dt><b>natatime($n, </b><b>$code</b><b>)</b></dt> 
<dd>This method returns an iterator which, on each call, returns $n more items from the array, in order, like &quot;natatime&quot; from List::MoreUtils. A coderef can optionally be provided; it will be called on each group of $n elements in the array. <p>This method accepts one or two arguments.</p> </dd> 
<dt><b>shallow_clone</b></dt> 
<dd>This method returns a shallow clone of the array reference. The return value is a reference to a new array with the same elements. It is <i>shallow</i> because any elements that were references in the original will be the <i>same</i> references in the clone.</dd> 
<dt><b>flatten</b></dt> 
<dd>This method returns a list of elements in the array. This method is an alias to the <i>elements</i> method.</dd> 
<dt><b>flatten_deep($level)</b></dt> 
<dd>This method returns a flattened list of elements in the array. Will flatten arrays contained within the root array recursively - depth is controlled by the optional $level parameter.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>MooX::HandlesVia</li>
</ul> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
