---
title: "MouseX::NativeTraits::ArrayRef(3)"
name: "mousex-nativetraits-arrayref"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-nativetraits-arrayref/"
description: "MouseX::NativeTraits::ArrayRef – Helper trait for ArrayRef attributes"
---

<p>MouseX::NativeTraits::ArrayRef – Helper trait for ArrayRef attributes</p> <h2>SYNOPSIS</h2>
<pre><code>    package Stuff;
    use Mouse;
    has 'options' =&gt; (
       traits     =&gt; ['Array'],
       is         =&gt; 'ro',
       isa        =&gt; 'ArrayRef[Str]',
       default    =&gt; sub { [] },
       handles    =&gt; {
           all_options    =&gt; 'elements',
           add_option     =&gt; 'push',
           map_options    =&gt; 'map',
           filter_options =&gt; 'grep',
           find_option    =&gt; 'first',
           get_option     =&gt; 'get',
           join_options   =&gt; 'join',
           count_options  =&gt; 'count',
           has_options    =&gt; 'count',
           has_no_options =&gt; 'is_empty',
           sorted_options =&gt; 'sort',
       },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an Array attribute which provides a number of array operations.</p> <h2>PROVIDED METHODS</h2>
<p>These methods are implemented in MouseX::NativeTraits::MethodProvider::ArrayRef.</p>
<dl> 
<dt><b>count</b></dt> 
<dd>Returns the number of elements in the array.  <pre>   $stuff = Stuff-&gt;new;
   $stuff-&gt;options([&quot;foo&quot;, &quot;bar&quot;, &quot;baz&quot;, &quot;boo&quot;]);
   my $count = $stuff-&gt;count_options;
   print &quot;$count\n&quot;; # prints 4
    </pre> </dd> 
<dt><b>is_empty</b></dt> 
<dd>Returns a boolean value that is true when the array has no elements.  <pre>   $stuff-&gt;has_no_options ? die &quot;No options!\n&quot; : print &quot;Good boy.\n&quot;;
    </pre> </dd> 
<dt><b>elements</b></dt> 
<dd>Returns all of the elements of the array.  <pre>   my @option = $stuff-&gt;all_options;
   print &quot;@options\n&quot;; # prints &quot;foo bar baz boo&quot;
    </pre> </dd> 
<dt><b>get($index)</b></dt> 
<dd>Returns an element of the array by its index. You can also use negative index numbers, just as with Perl's core array handling.  <pre>   my $option = $stuff-&gt;get_option(1);
   print &quot;$option\n&quot;; # prints &quot;bar&quot;
    </pre> </dd> 
<dt><b>pop</b></dt> 
 
<dt><b>push($value1, </b><b>$value2</b><b>, value3 ...)</b></dt> 
 
<dt><b>shift</b></dt> 
 
<dt><b>unshift($value1, </b><b>$value2</b><b>, value3 ...)</b></dt> 
 
<dt><b>splice($offset, </b><b>$length</b><b>, </b><b>@values</b><b>)</b></dt> 
<dd>These methods are all equivalent to the Perl core functions of the same name.</dd> 
<dt><b>first( sub { ... } )</b></dt> 
<dd>This method returns the first item matching item in the array, just like List::Util's &quot;first&quot; function. The matching is done with a subroutine reference you pass to this method. The reference will be called against each element in the array until one matches or all elements have been checked.  <pre>   my $found = $stuff-&gt;find_option( sub { /^b/ } );
   print &quot;$found\n&quot;; # prints &quot;bar&quot;
    </pre> </dd> 
<dt><b>any( sub { ... } )</b></dt> 
<dd>This method returns true if any item in the array meets the criterion given through the subroutine, otherwise returns false. It sets $_ for each item in the array.</dd> 
<dt><b>grep( sub { ... } )</b></dt> 
<dd>This method returns every element matching a given criteria, just like Perl's core &quot;grep&quot; function. This method requires a subroutine which implements the matching logic.  <pre>   my @found = $stuff-&gt;filter_options( sub { /^b/ } );
   print &quot;@found\n&quot;; # prints &quot;bar baz boo&quot;
    </pre> </dd> 
<dt><b>map( sub { ... } )</b></dt> 
<dd>This method transforms every element in the array and returns a new array, just like Perl's core &quot;map&quot; function. This method requires a subroutine which implements the transformation.  <pre>   my @mod_options = $stuff-&gt;map_options( sub { $_ . &quot;-tag&quot; } );
   print &quot;@mod_options\n&quot;; # prints &quot;foo-tag bar-tag baz-tag boo-tag&quot;
    </pre> </dd> 
<dt><b>apply( sub { ... } )</b></dt> 
<dd>This method also transform every element in the array and returns a new array, just like List::MoreUtils's &quot;apply&quot; function.his is similar to &quot;map&quot;, but does not modify the element of the array.</dd> 
<dt><b>reduce( sub { ... } )</b></dt> 
<dd>This method condenses an array into a single value, by passing a function the value so far and the next value in the array, just like List::Util's &quot;reduce&quot; function. The reducing is done with a subroutine reference you pass to this method.  <pre>   my $found = $stuff-&gt;reduce_options( sub { $_[0] . $_[1] } );
   print &quot;$found\n&quot;; # prints &quot;foobarbazboo&quot;
    </pre> </dd> 
<dt><b>sort( \&amp;compare )</b></dt> 
<dd>Returns the array in sorted order. <p>You can provide an optional subroutine reference to sort with (as you can with Perl's core &quot;sort&quot; function). However, instead of using $a and $b, you will need to use $_[0] and $_[1] instead.</p>  <pre>   # ascending ASCIIbetical
   my @sorted = $stuff-&gt;sort_options();
   # Descending alphabetical order
   my @sorted_options = $stuff-&gt;sort_options( sub { lc $_[1] cmp lc $_[0] } );
   print &quot;@sorted_options\n&quot;; # prints &quot;foo boo baz bar&quot;
    </pre> </dd> 
<dt><b>sort_in_place( \&amp;compare )</b></dt> 
<dd>Sorts the array <i>in place</i>, modifying the value of the attribute. <p>You can provide an optional subroutine reference to sort with (as you can with Perl's core &quot;sort&quot; function). However, instead of using $a and $b, you will need to use $_[0] and $_[1] instead.</p> </dd> 
<dt><b>sort_by( \&amp;by, \&amp;compare )</b></dt> 
<dd>Returns the array in sorted order, applying <i>\&amp;by</i> function to each item. <p>This is equivalent to &quot;sort(sub{ by($_[0]) cmp by($_[1]) })&quot;, but implemented effectively.</p> <p>Currently (as of Moose 0.98) this is a Mouse specific method.</p> </dd> 
<dt><b>sort_in_place_by( \&amp;by, \&amp;compare )</b></dt> 
<dd>Sorts the array, applying <i>\&amp;by</i> function to each item, modifying the value of the attribute. <p>This is equivalent to &quot;sort_in_place(sub{ by($_[0]) cmp by($_[1]) })&quot;, but implemented effectively.</p> <p>Currently (as of Moose 0.98) this is a Mouse specific method.</p> </dd> 
<dt><b>shuffle</b></dt> 
<dd>Returns the array, with indices in random order, like &quot;shuffle&quot; from List::Util.</dd> 
<dt><b>uniq</b></dt> 
<dd>Returns the array, with all duplicate elements removed, like &quot;uniq&quot; from List::MoreUtils.</dd> 
<dt><b>join($str)</b></dt> 
<dd>Joins every element of the array using the separator given as argument, just like Perl's core &quot;join&quot; function.  <pre>   my $joined = $stuff-&gt;join_options( ':' );
   print &quot;$joined\n&quot;; # prints &quot;foo:bar:baz:boo&quot;
    </pre> </dd> 
<dt><b>set($index, </b><b>$value</b><b>)</b></dt> 
<dd>Given an index and a value, sets the specified array element's value.</dd> 
<dt><b>delete($index)</b></dt> 
<dd>Removes the element at the given index from the array.</dd> 
<dt><b>insert($index, </b><b>$value</b><b>)</b></dt> 
<dd>Inserts a new element into the array at the given index.</dd> 
<dt><b>clear</b></dt> 
<dd>Empties the entire array, like &quot;@array = ()&quot;.</dd> 
<dt><b>accessor</b></dt> 
<dd>This method provides a get/set accessor for the array, based on array indexes. If passed one argument, it returns the value at the specified index. If passed two arguments, it sets the value of the specified index.</dd> 
<dt><b>for_each(sub{ ... })</b></dt> 
<dd>This method calls the given subroutine with each element of the array, like Perl's core &quot;foreach&quot; statement. <p>Currently (as of Moose 0.98) this is a Mouse specific method.</p> </dd> 
<dt><b>for_each_pair( sub{ ... } )</b></dt> 
<dd>This method calls the given subroutine with each two element of the array, as if the array is a list of pairs. <p>Currently (as of Moose 0.98) this is a Mouse specific method.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider_class</b></dt> 
 
<dt><b>helper_type</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>MouseX::NativeTraits</p>
