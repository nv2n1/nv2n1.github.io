---
title: "Iterator::Util(3)"
name: "iterator-util"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iterator-util/"
description: "Iterator::Util – Essential utilities for the Iterator class."
---

<p>Iterator::Util – Essential utilities for the Iterator class.</p> <h2>VERSION</h2>
<p>This documentation describes version 0.02 of Iterator::Util, August 23, 2005.</p> <h2>SYNOPSIS</h2>
<pre><code> use Iterator::Util;
 # Transform sequences
 $iterator = imap { transformation code } $some_other_iterator;
 # Filter sequences
 $iterator = igrep { condition code } $some_other_iterator;
 # Range of values  (arithmetic sequence)
 $iter = irange ($start, $end, $increment);
 $iter = irange ($start, $end);
 $iter = irange ($start);
 # Iterate over an arbitrary list
 $iter = ilist (item, item, ...);
 $iter = ilist (@items);
 # Iterate over an array, by reference
 $iter = iarray (\@array);
 # Return at most $num items from an iterator
 $iter   = ihead ($num, $some_other_iterator);
 @values = ihead ($num, $some_other_iterator);
 # Append multiple iterators into one
 $iter = iappend ($it1, $it2, $it3, ...);
 # Apply a function to pairs of iterator values
 $iter = ipairwise {code} $iter_A, $iter_B;
 # Skip the first $num values of an iterator
 $iter = iskip ($num, $some_other_iterator);
 # Skip values from an iterator until a condition is met
 $iter = iskip_until {code} $some_other_iterator;
 # Mesh iterators together
 $iter = imesh ($iter, $iter, ...);
 $iter = izip  ($iter, $iter, ...);
 # Return each value of an iterator once
 $iter = iuniq ($another_iterator);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements many useful functions for creating and manipulating iterator objects.</p>
<p>An &quot;iterator&quot; is an object, represented as a code block that generates the &quot;next value&quot; of a sequence, and generally implemented as a closure. For further information, including a tutorial on using iterator objects, see the Iterator documentation.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>imap</dt> 
<dd> <pre> $iter = imap { transformation code } $some_other_iterator;
    </pre> <p>Returns an iterator that is a transformation of some other iterator. Within the transformation code, $_ is set to each value of the other iterator, in turn.</p> <p><i>Examples:</i></p>  <pre> $evens   = imap { $_ * 2  }  irange (0);  # returns 0, 2, 4, ...
 $squares = imap { $_ * $_ }  irange (7);  # 49, 64, 81, 100, ...
    </pre> </dd> 
<dt>igrep</dt> 
<dd> <pre> $iter = igrep { condition } $some_other_iterator;
    </pre> <p>Returns an iterator that selectively returns values from some other iterator. Within the &quot;condition&quot; code, $_ is set to each value of the other iterator, in turn.</p> <p><i>Examples:</i></p>  <pre> $fives = igrep { $_ % 5 == 0 } irange (0,10);   # returns 0, 5, 10
 $small = igrep { $_ &lt; 10 }     irange (8,12);   # returns 8, 9
    </pre> </dd> 
<dt>irange</dt> 
<dd> <pre> $iter = irange ($start, $end, $increment);
 $iter = irange ($start, $end);
 $iter = irange ($start);
    </pre> <p>&quot;irange&quot; returns a sequence of numbers. The sequence begins with $start, ends at $end, and steps by $increment. This is sort of the Iterator version of a &quot;for&quot; loop.</p> <p>If $increment is not specified, 1 is used. $increment may be negative -- or even zero, in which case iterator returns an infinite sequence of $start.</p> <p>If $end is not specified (is &quot;undef&quot;), the sequence is infinite.</p> <p><i>Examples:</i></p>  <pre> $iter = irange (1, 2);           #  Iterate from 1 to 2
 $val  = $iter-&gt;value();          #  $val is now 1.
 $val  = $iter-&gt;value();          #  $val is now 2.
 $bool = $iter-&gt;is_exhausted();   #  $bool is now true.
 $iter = irange (10, 8, -1);      #  Iterate from 10 down to 8
 $iter = irange (1);              #  Iterate from 1, endlessly.
    </pre> </dd> 
<dt>ilist</dt> 
<dd> <pre> $iter = ilist (@items);
    </pre> <p>Returns an iterator that iterates over an arbitrary sequence of values. It's sort of an Iterator version of &quot;foreach&quot;.</p> <p>This function makes an internal copy of the list, so it may not be appropriate for an extremely large list.</p> <p><i>Example:</i></p>  <pre> $iter = ilist (4, 'minus five', @foo, 7);
 $val  = $iter-&gt;value();          # $val is now 4
 $val  = $iter-&gt;value();          # $val is now 'minus five'
 ...
    </pre> </dd> 
<dt>iarray</dt> 
<dd> <pre> $iter = iarray (\@array);
    </pre> <p>Returns an iterator that iterates over an array. Note that since it uses a reference to that array, if you modify the array, that will be reflected in the values returned by the iterator. This may be What You Want. Or it may cause Hard-To-Find Bugs.</p> </dd> 
<dt>ihead</dt> 
<dd> <pre> $iter   = ihead ($num, $some_other_iterator);
 @values = ihead ($num, $some_iterator);
    </pre> <p>In scalar context, creates an iterator that returns at most $num items from another iterator, then stops.</p> <p>In list context, returns the first $num items from the iterator. If $num is &quot;undef&quot;, all remaining values are pulled from the iterator until it is exhausted. Use &quot;undef&quot; with caution; iterators can be huge -- or infinite.</p> <p><i>Examples:</i></p>  <pre> $iota5 = ihead 5, irange 1;    # returns 1, 2, 3, 4, 5.
 $iter = irange 1;            # infinite sequence, starting with 1
 @vals = ihead (5, $iter);    # @vals is (1, 2, 3, 4, 5)
 $nextval = $iter-&gt;value;     # $nextval is 6.
    </pre> </dd> 
<dt>iappend</dt> 
<dd> <pre> $iter = iappend (@list_of_iterators);
    </pre> <p>Creates an iterator that consists of any number of other iterators glued together. The resulting iterator pulls values from the first iterator until it's exhausted, then from the second, and so on.</p> </dd> 
<dt>ipairwise</dt> 
<dd> <pre> $iter = ipairwise {code} $it_A, $it_B;
    </pre> <p>Creates a new iterator which applies &quot;{code}&quot; to pairs of elements of two other iterators, $it_A and $it_B in turn. The pairs are assigned to $a and $b before invoking the code.</p> <p>The new iterator is exhausted when either $it_A or $it_B are exhausted.</p> <p>This function is analogous to the pairwise function from List::MoreUtils.</p> <p><i>Example:</i></p>  <pre> $first  = irange 1;                              # 1,  2,  3,  4, ...
 $second = irange 4, undef, 2;                    # 4,  6,  8, 10, ...
 $third  = ipairwise {$a * $b} $first, $second;   # 4, 12, 24, 40, ...
    </pre> </dd> 
<dt>iskip</dt> 
<dd> <pre> $iter = iskip ($num, $another_iterator);
    </pre> <p>Returns an iterator that contains the values of $another_iterator, minus the first $num values. In other words, skips the first $num values of $another_iterator.</p> <p><i>Example:</i></p>  <pre> $iter = ilist (24, -1, 7, 8);        # Bunch of random values
 $cdr  = iskip 1, $iter;              # &quot;pop&quot; the first value
 $val  = $cdr-&gt;value();               # $val is -1.
    </pre> </dd> 
<dt>iskip_until</dt> 
<dd> <pre> $iter = iskip_until {code} $another_iterator;
    </pre> <p>Returns an iterator that skips the leading values of $another_iterator until &quot;{code}&quot; evaluates to true for one of its values. &quot;{code}&quot; can refer to the current value as $_.</p> <p><i>Example:</i></p>  <pre> $iter = iskip_until {$_ &gt; 5}  irange 1;    # returns 6, 7, 8, 9, ...
    </pre> </dd> 
<dt>imesh</dt> 
 
<dt>izip</dt> 
<dd> <pre> $iter = imesh ($iter1, $iter2, ...);
    </pre> <p>This iterator accepts any number of other iterators, and &quot;meshes&quot; their values together. First it returns the first value of the first iterator, then the first value of the second iterator, and so on, until it has returned the first value of all of its iterator arguments. Then it goes back and returns the second value of the first iterator, and so on. It stops when any of its iterator arguments is exhausted.</p> <p><i>Example:</i></p>  <pre> $i1 = ilist ('a', 'b', 'c');
 $i2 = ilist (1, 2, 3);
 $i3 = ilist ('rock', 'paper', 'scissors');
 $iter = imesh ($i1, $i2, $i3);
 # $iter will return, in turn, 'a', 1, 'rock', 'b', 2, 'paper', 'c',...
    </pre> <p>&quot;izip&quot; is a synonym for &quot;imesh&quot;.</p> </dd> 
<dt>iuniq</dt> 
<dd> <pre> $iter = iuniq ($another_iterator);
    </pre> <p>Creates an iterator to return unique values from another iterator; weeds out duplicates.</p> <p><i>Example:</i></p>  <pre> $iter = ilist (1, 2, 2, 3, 1, 4);
 $uniq = iuniq ($iter);            # returns 1, 2, 3, 4.
    </pre> </dd>
</dl> <h2>EXPORTS</h2>
<p>All function names are exported to the caller's namespace by default.</p> <h2>DIAGNOSTICS</h2>
<p>Iterator::Util uses Exception::Class objects for throwing exceptions. If you're not familiar with Exception::Class, don't worry; these exception objects work just like $@ does with &quot;die&quot; and &quot;croak&quot;, but they are easier to work with if you are trapping errors.</p>
<p>See the Iterator module documentation for more information on trapping and handling these exceptions.</p>
<ul> <li>Parameter Errors <p>Class: &quot;Iterator::X::Parameter_Error&quot;</p> <p>You called an Iterator method with one or more bad parameters. Since this is almost certainly a coding error, there is probably not much use in handling this sort of exception.</p> <p>As a string, this exception provides a human-readable message about what the problem was.</p> </li> <li>Exhausted Iterators <p>Class: &quot;Iterator::X::Exhausted&quot;</p> <p>You called &quot;value|Iterator/value&quot; on an iterator that is exhausted; that is, there are no more values in the sequence to return.</p> <p>As a string, this exception is &quot;Iterator is exhausted.&quot;</p> </li> <li>User Code Exceptions <p>Class: &quot;Iterator::X::User_Code_Error&quot;</p> <p>This exception is thrown when the sequence generation code throws any sort of error besides &quot;Am_Now_Exhausted&quot;. This could be because your code explicitly threw an error (that is, &quot;die&quot;d), or because it otherwise encountered an exception (any runtime error).</p> <p>This exception has one method, &quot;eval_error&quot;, which returns the original $@ that was trapped by the Iterator object. This may be a string or an object, depending on how &quot;die&quot; was invoked.</p> <p>As a string, this exception evaluates to the stringified $@.</p> </li> <li>I/O Errors <p>Class: &quot;Iterator::X::IO_Error&quot;</p> <p>This exception is thrown when any sort of I/O error occurs; this only happens with the filesystem iterators.</p> <p>This exception has one method, &quot;os_error&quot;, which returns the original $! that was trapped by the Iterator object.</p> <p>As a string, this exception provides some human-readable information along with $!.</p> </li> <li>Internal Errors <p>Class: &quot;Iterator::X::Internal_Error&quot;</p> <p>Something happened that I thought couldn't possibly happen. I would appreciate it if you could send me an email message detailing the circumstances of the error.</p> </li>
</ul> <h2>REQUIREMENTS</h2>
<p>Requires the following additional modules:</p>
<p>Iterator</p> <h2>SEE ALSO</h2>
<p><i>Higher Order Perl</i>, Mark Jason Dominus, Morgan Kauffman 2005.</p>
<p>&lt;http://perl.plover.com/hop/&gt;</p> <h2>THANKS</h2>
<p>Much thanks to Will Coleda and Paul Lalli (and the RPI lily crowd in general) for suggestions for the pre-release version.</p> <h2>AUTHOR / COPYRIGHT</h2>
<p>Eric J. Roode, roode@cpan.org</p>
<p>Copyright (c) 2005 by Eric J. Roode. All Rights Reserved. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>To avoid my spam filter, please include &quot;Perl&quot;, &quot;module&quot;, or this module's name in the message's subject line, and/or GPG-sign your message.</p>
