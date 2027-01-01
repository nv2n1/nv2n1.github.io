---
title: "Moose::Meta::Attribute::Native::Trait::Array(3)"
name: "moose-meta-attribute-native-trait-array"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-attribute-native-trait-array/"
description: "Moose::Meta::Attribute::Native::Trait::Array – Helper trait for ArrayRef attributes"
---

<p>Moose::Meta::Attribute::Native::Trait::Array – Helper trait for ArrayRef attributes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>    package Stuff;
    use Moose;
    has 'options' =&gt; (
        traits  =&gt; ['Array'],
        is      =&gt; 'ro',
        isa     =&gt; 'ArrayRef[Str]',
        default =&gt; sub { [] },
        handles =&gt; {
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
    );
    no Moose;
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This trait provides native delegation methods for array references.</p> <h2>DEFAULT TYPE</h2>
<p>If you don't provide an &quot;isa&quot; value for your attribute, it will default to &quot;ArrayRef&quot;.</p> <h2>PROVIDED METHODS</h2>
<ul> <li><b>count</b> <p>Returns the number of elements in the array.</p>  <pre>  $stuff = Stuff-&gt;new;
  $stuff-&gt;options( [ &quot;foo&quot;, &quot;bar&quot;, &quot;baz&quot;, &quot;boo&quot; ] );
  print $stuff-&gt;count_options; # prints 4
    </pre> <p>This method does not accept any arguments.</p> </li> <li><b>is_empty</b> <p>Returns a boolean value that is true when the array has no elements.</p>  <pre>  $stuff-&gt;has_no_options ? die &quot;No options!\n&quot; : print &quot;Good boy.\n&quot;;
    </pre> <p>This method does not accept any arguments.</p> </li> <li><b>elements</b> <p>In list context, returns all of the elements of the array as a list.</p> <p>In scalar context, returns the number of elements in the array.</p>  <pre>  my @options = $stuff-&gt;all_options;
  print &quot;@options&quot;;    # prints &quot;foo bar baz boo&quot;
  print scalar $stuff-&gt;all_options; # prints 4
    </pre> <p>This method does not accept any arguments.</p> </li> <li><b>get($index)</b> <p>Returns an element of the array by its index. You can also use negative index numbers, just as with Perl's core array handling.</p>  <pre>  my $option = $stuff-&gt;get_option(1);
  print &quot;$option\n&quot;;    # prints &quot;bar&quot;
    </pre> <p>If the specified element does not exist, this will return &quot;undef&quot;.</p> <p>This method accepts just one argument.</p> </li> <li><b>pop</b> <p>Just like Perl's builtin &quot;pop&quot;.</p> <p>This method does not accept any arguments.</p> </li> <li><b>push($value1, </b><b>$value2</b><b>, value3 ...)</b> <p>Just like Perl's builtin &quot;push&quot;. Returns the number of elements in the new array.</p> <p>This method accepts any number of arguments.</p> </li> <li><b>shift</b> <p>Just like Perl's builtin &quot;shift&quot;.</p> <p>This method does not accept any arguments.</p> </li> <li><b>unshift($value1, </b><b>$value2</b><b>, value3 ...)</b> <p>Just like Perl's builtin &quot;unshift&quot;. Returns the number of elements in the new array.</p> <p>This method accepts any number of arguments.</p> </li> <li><b>splice($offset, </b><b>$length</b><b>, </b><b>@values</b><b>)</b> <p>Just like Perl's builtin &quot;splice&quot;. In scalar context, this returns the last element removed, or &quot;undef&quot; if no elements were removed. In list context, this returns all the elements removed from the array.</p> <p>This method requires at least one argument.</p> </li> <li><b>first( sub { ... } )</b> <p>This method returns the first matching item in the array, just like List::Util's &quot;first&quot; function. The matching is done with a subroutine reference you pass to this method. The subroutine will be called against each element in the array until one matches or all elements have been checked. Each list element will be available to the sub in $_.</p>  <pre>  my $found = $stuff-&gt;find_option( sub {/^b/} );
  print &quot;$found\n&quot;;    # prints &quot;bar&quot;
    </pre> <p>This method requires a single argument.</p> </li> <li><b>first_index( sub { ... } )</b> <p>This method returns the index of the first matching item in the array, just like &quot;first_index&quot; in List::SomeUtils. The matching is done with a subroutine reference you pass to this method. The subroutine will be called against each element in the array until one matches or all elements have been checked. Each list element will be available to the sub in $_. If no match is made, -1 is returned.</p> <p>This method requires a single argument.</p> </li> <li><b>grep( sub { ... } )</b> <p>This method returns every element matching a given criteria, just like Perl's core &quot;grep&quot; function. This method requires a subroutine which implements the matching logic; each list element will be available to the sub in $_.</p>  <pre>  my @found = $stuff-&gt;filter_options( sub {/^b/} );
  print &quot;@found\n&quot;;    # prints &quot;bar baz boo&quot;
    </pre> <p>This method requires a single argument.</p> </li> <li><b>map( sub { ... } )</b> <p>This method transforms every element in the array and returns a new array, just like Perl's core &quot;map&quot; function. This method requires a subroutine which implements the transformation; each list element will be available to the sub in $_.</p>  <pre>  my @mod_options = $stuff-&gt;map_options( sub { $_ . &quot;-tag&quot; } );
  print &quot;@mod_options\n&quot;;    # prints &quot;foo-tag bar-tag baz-tag boo-tag&quot;
    </pre> <p>This method requires a single argument.</p> </li> <li><b>reduce( sub { ... } )</b> <p>This method turns an array into a single value, by passing a function the value so far and the next value in the array, just like List::Util's &quot;reduce&quot; function. The reducing is done with a subroutine reference you pass to this method; each list element will be available to the sub in $_.</p>  <pre>  my $found = $stuff-&gt;reduce_options( sub { $_[0] . $_[1] } );
  print &quot;$found\n&quot;;    # prints &quot;foobarbazboo&quot;
    </pre> <p>This method requires a single argument.</p> </li> <li><b>sort</b></li> <li><b>sort( sub { ... } )</b> <p>Returns the elements of the array (not an array reference) in sorted order, or, like &quot;elements&quot;, returns the number of elements in the array in scalar context.</p> <p>You can provide an optional subroutine reference to sort with (as you can with Perl's core &quot;sort&quot; function). However, instead of using $a and $b in this subroutine, you will need to use $_[0] and $_[1].</p>  <pre>  # ascending ASCIIbetical
  my @sorted = $stuff-&gt;sort_options();
  # Descending alphabetical order
  my @sorted_options = $stuff-&gt;sort_options( sub { lc $_[1] cmp lc $_[0] } );
  print &quot;@sorted_options\n&quot;;    # prints &quot;foo boo baz bar&quot;
    </pre> <p>This method accepts a single argument.</p> </li> <li><b>sort_in_place</b></li> <li><b>sort_in_place( sub { ... } )</b> <p>Sorts the array <i>in place</i>, modifying the value of the attribute.</p> <p>You can provide an optional subroutine reference to sort with (as you can with Perl's core &quot;sort&quot; function). However, instead of using $a and $b, you will need to use $_[0] and $_[1] instead.</p> <p>This method does not define a return value.</p> <p>This method accepts a single argument.</p> </li> <li><b>shuffle</b> <p>Returns the elements of the array in random order, like &quot;shuffle&quot; from List::Util.</p> <p>This method does not accept any arguments.</p> </li> <li><b>uniq</b> <p>Returns the array with all duplicate elements removed, like &quot;uniq&quot; in List::Util.</p> <p>This method does not accept any arguments.</p> </li> <li><b>join($str)</b> <p>Joins every element of the array using the separator given as argument, just like Perl's core &quot;join&quot; function.</p>  <pre>  my $joined = $stuff-&gt;join_options(':');
  print &quot;$joined\n&quot;;    # prints &quot;foo:bar:baz:boo&quot;
    </pre> <p>This method requires a single argument.</p> </li> <li><b>set($index, </b><b>$value</b><b>)</b> <p>Given an index and a value, sets the specified array element's value.</p> <p>This method returns the value at $index after the set.</p> <p>This method requires two arguments.</p> </li> <li><b>delete($index)</b> <p>Removes the element at the given index from the array.</p> <p>This method returns the deleted value. Note that if no value exists, it will return &quot;undef&quot;.</p> <p>This method requires one argument.</p> </li> <li><b>insert($index, </b><b>$value</b><b>)</b> <p>Inserts a new element into the array at the given index.</p> <p>This method returns the new value at $index.</p> <p>This method requires two arguments.</p> </li> <li><b>clear</b> <p>Empties the entire array, like &quot;@array = ()&quot;.</p> <p>This method does not define a return value.</p> <p>This method does not accept any arguments.</p> </li> <li><b>accessor($index)</b></li> <li><b>accessor($index, </b><b>$value</b><b>)</b> <p>This method provides a get/set accessor for the array, based on array indexes. If passed one argument, it returns the value at the specified index. If passed two arguments, it sets the value of the specified index.</p> <p>When called as a setter, this method returns the new value at $index.</p> <p>This method accepts one or two arguments.</p> </li> <li><b>natatime($n)</b></li> <li><b>natatime($n, </b><b>$code</b><b>)</b> <p>This method returns an iterator which, on each call, returns $n more items from the array, in order, like &quot;natatime&quot; in List::SomeUtils.</p> <p>If you pass a coderef as the second argument, then this code ref will be called on each group of $n elements in the array until the array is exhausted.</p> <p>This method accepts one or two arguments.</p> </li> <li><b>shallow_clone</b> <p>This method returns a shallow clone of the array reference. The return value is a reference to a new array with the same elements. It is <i>shallow</i> because any elements that were references in the original will be the <i>same</i> references in the clone.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
