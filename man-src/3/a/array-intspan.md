---
title: "Array::IntSpan(3)"
name: "array-intspan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-intspan/"
description: "Array::IntSpan – Handles arrays of scalars or objects using integer ranges"
---

<p>Array::IntSpan – Handles arrays of scalars or objects using integer ranges</p> <h2>SYNOPSIS</h2>
<pre><code>  use Array::IntSpan;
  my $foo = Array::IntSpan-&gt;new([0, 59, 'F'], [60, 69, 'D'], [80, 89, 'B']);
  print "A score of 84% results in a ".$foo-&gt;lookup(84).".\n";
  unless (defined($foo-&gt;lookup(70))) {
    print "The grade for the score 70% is currently undefined.\n";
  }
  $foo-&gt;set_range(70, 79, 'C');
  print "A score of 75% now results in a ".$foo-&gt;lookup(75).".\n";
  $foo-&gt;set_range(0, 59, undef);
  unless (defined($foo-&gt;lookup(40))) {
    print "The grade for the score 40% is now undefined.\n";
  }
  $foo-&gt;set_range(87, 89, 'B+');
  $foo-&gt;set_range(85, 100, 'A');
  $foo-&gt;set_range(100, 1_000_000, 'A+');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Array::IntSpan&quot; brings the speed advantages of &quot;Set::IntSpan&quot; (written by Steven McDougall) to arrays. Uses include manipulating grades, routing tables, or any other situation where you have mutually exclusive ranges of integers that map to given values.</p>
<p>The new version of &quot;Array::IntSpan&quot; is also able to consolidate the ranges by comparing the adjacent values of the range. If 2 adjacent values are identical, the 2 adjacent ranges are merged.</p> <h2>Ranges of objects</h2>
<p>&quot;Array::IntSpan&quot; can also handle objects instead of scalar values.</p>
<p>But for the consolidation to work, the payload class must overload the &quot;&quot;, &quot;eq&quot; and &quot;==&quot; operators to perform the consolidation comparisons.</p>
<p>When a get_range method is called to a range of objects, it will return a new range of object referencess. These object references points to the objects stored in the original range. In other words the objects contained in the returned range are <b>not</b> copied.</p>
<p>Thus if the user calls a methods on the objects contained in the returned range, the method is actually invoked on the objects stored in the original range.</p>
<p>When a get_range method is called on a range of objects, several things may happen:</p>
<ul> <li>The get_range spans empty slots. By default the returned range will skip the empty slots. But the user may provide a callback to create new objects (for instance). See details below.</li> <li>The get_range splits existing ranges. By default, the split range will contains the same object reference. The user may provide callback to perform the object copy so that the split range will contains different objects. See details below.</li>
</ul> <h2>Ranges specified with integer fields</h2>
<ul> <li>&quot;Array::IntSpan::IP&quot; is also provided with the distribution. It lets you use IP addresses in any of three forms (dotted decimal, network string, and integer) for the indices into the array. See the POD for that module for more information. See Array::IntSpan::IP for details.</li> <li>&quot;Array::IntSpan::Fields&quot; is also provided with the distribution. It let you specify an arbitrary specification to handle ranges with strings made of several integer separared by dots (like IP addresses of ANSI SS7 point codes). See Array::IntSpan::Fields for details.</li>
</ul> <h2>METHODS</h2> <h3>new (...)</h3>
<p>The &quot;new&quot; method takes an optional list of array elements. The elements should be in the form &quot;[start_index, end_index, value]&quot;. They should be in sorted order and there should be no overlaps. The internal method &quot;_check_structure&quot; will be called to verify the data is correct. If you wish to avoid the performance penalties of checking the structure, you can use &quot;Data::Dumper&quot; to dump an object and use that code to reconstitute it.</p> <h3>clear</h3>
<p>Clear the range.</p> <h3>set_range (start, end, value [, code ref] )</h3>
<p>This method takes three parameters - the &quot;start_index&quot;, the &quot;end_index&quot;, and the &quot;value&quot;. If you wish to erase a range, specify &quot;undef&quot; for the &quot;value&quot;. It properly deals with overlapping ranges and will replace existing data as appropriate. If the new range lies after the last existing range, the method will execute in O(1) time. If the new range lies within the existing ranges, the method executes in O(n) time, where n is the number of ranges. It does not consolidate contiguous ranges that have the same &quot;value&quot;.</p>
<p>If you have a large number of inserts to do, it would be beneficial to sort them first. Sorting is O(n lg(n)), and since appending is O(1), that will be considerably faster than the O(n^2) time for inserting n unsorted elements.</p>
<p>The method returns 0 if there were no overlapping ranges and 1 if there were.</p>
<p>The optional code ref is called back when an existing range is split. For instance if the original range is &quot;[0,10,$foo_obj]&quot; and set_range is called with &quot;[5,7,$bar_obj']&quot;, the callback will be called twice:</p>

<pre> $callback-&gt;(0, 4,$foo_obj)
 $callback-&gt;(8,10,$foo_obj)
</pre>
<p>It will be the callback responsibility to make sure that the range &quot;0-4&quot; and &quot;7-10&quot; holds 2 <i>different</i> objects.</p> <h3>set( index, value [, code ref] )</h3>
<p>Set a single value. This may split an existing range. Actually calls:</p>

<pre> set_range( index, index, value [, code ref] )
</pre> <h3>set_range_as_string ( index, string [, code ref] )</h3>
<p>Set one one several ranges specified with a string. Ranges are separated by &quot;-&quot;. Several ranges can be specified with commas.</p>
<p>Example:</p>

<pre>  set_range_as_string( '1-10,13, 14-20', 'foo')
</pre>
<p>White space are ignored.</p> <h3>get_range (start, end [, filler | undef , copy_cb [, set_cb]])</h3>
<p>This method returns a range (actually an Array::IntSpan object) from &quot;start&quot; to &quot;end&quot;.</p>
<p>If &quot;start&quot; and &quot;end&quot; span empty slot in the original range, get_range will skip the empty slots. If a &quot;filler&quot; value is provided, get_range will fill the slots with it.</p>

<pre> original range    : [2-4,X],[7-9,Y],[12-14,Z]
 get_range(3,8)    : [3-4,X],[7-8,Y]
 get_range(2,10,f) : [3-4,X],[5-6,f],[7-8,Y]
</pre>
<p>If the &quot;filler&quot; parameter is a CODE reference, the filler value will be the one returned by the sub ref. The sub ref is invoked with &quot;(start,end)&quot;, i.e. the range of the empty span to fill (&quot;get_range(5,6)&quot; in the example above). When handling object, the sub ref can invoke an object constructor.</p>
<p>If &quot;start&quot; or &quot;end&quot; split an original range in 2, the default behavior is to copy the value or object ref contained in the original range:</p>

<pre> original range     : [1-4,X]
 split range        : [1-1,X],[2-2,X],[3-4,X]
 get_range(2)       : [2-2,X]
</pre>
<p>If the original range contains object, this may lead to disapointing results. In the example below the 2 ranges contains references (&quot;obj_a&quot;) that points to the same object:</p>

<pre> original range     : [1-4,obj_a]
 split range        : [1-1,obj_a],[2-2,obj_a],[3-4,obj_a]
 get_range(2)       : [2-2,obj_a]
</pre>
<p>Which means that invoking a method on the object returned by get_range(2) will also be invoked on the range 1-4 of the original range which may not be what you want.</p>
<p>If &quot;get_range&quot; is invoked with a copy parameter (actually a code reference), the result of this routine will be stored in the split range <i>outside</i> of the get_range:</p>

<pre> original range     : [1-4,X]
 get_range(2)       : [2-2,X]
 split range        : [1-1,copy_of_X],[2-2,X],[3-4,copy_of_X]
</pre>
<p>When dealing with object, the sub ref should provide a copy of the object:</p>

<pre> original range     : [1-4,obj_a]
 get_range(2)       : [2-2,obj_a]
 split range        : [1-1,obj_a1],[2-2,obj_a],[3-4,obj_a2]
</pre>
<p>Note that the &quot;obj_a&quot; contained in the &quot;split range&quot; and the &quot;obj_a&quot; contained in the returned range point to the <i>same object</i>.</p>
<p>The sub ref is invoked with &quot;(start,end,obj_a)&quot; and is expected to return a copy of &quot;obj_a&quot; that will be stored in the split ranges. In the example above, 2 different copies are made: &quot;obj_a1&quot; and &quot;obj_a2&quot;.</p>
<p>Last, a 3rd callback may be defined by the user: the &quot;set_cb&quot;. This callback will be used when the range start or end that holds an object changes. In the example above, the &quot;set_cb&quot; will be called this way:</p>

<pre> $obj_a-&gt;&amp;$set_cb(2,2) ;
</pre>
<p>As a matter of fact, the 3 callback can be used in the same call. In the example below, &quot;get_range&quot; is invoked with 3 subs refs: &quot;\&amp;f,\&amp;cp,\&amp;set&quot;:</p>

<pre> original range     : [1-4,obj_a],[7-9,obj_b]
 get_range(3-8,...) : [3-4,obj_a],[5-6,obj_fill],[7-8,obj_b]
 split range        : [1-2,obj_a1], [3-4,obj_a],[5-6,obj_fill],
                      [7-8,obj_b],[9-9,obj_b1]
</pre>
<p>To obtain this, get_range will perform the following calls:</p>

<pre> $obj_fill = &amp;f ;
 $obj_a1 = &amp;cp(5,6,obj_a);
 &amp;set(3,4,$obj_a) ;
 $obj_b = &amp;cp(9,9,obj_b) ;
 &amp;set(7-8,obj_b) ;
</pre> <h3>get_range_list</h3>
<p>In scalar context, returns a list of range in a string like: &quot;&quot;1-5,7,9-11&quot;&quot;.</p>
<p>In list context retunrs a list of list, E.g. &quot; ( [1,5], [7,7], 9,11])&quot;.</p> <h3>lookup( index )</h3>
<p>This method takes as a single parameter the &quot;index&quot; to look up. If there is an appropriate range, the method will return the associated value. Otherwise, it returns &quot;undef&quot;.</p> <h3>get_element( element_number )</h3>
<p>Returns an array containing the Nth range element:</p>

<pre> ( start, end, value )
</pre> <h3>consolidate( [ bottom, top , [ set_cb ]] )</h3>
<p>This function scans the range from the range index &quot;bottom&quot; to &quot;top&quot; and compare the values held by the adjacent ranges. If the values are identical, the adjacent ranges are merged.</p>
<p>The comparison is made with the &quot;==&quot; operator. Objects stored in the range <b>must</b> overload the &quot;==&quot; operator. If not, the comparison is made with the standard stringification of an object and the merge never happens.</p>
<p>If provided, the &quot;set_cb&quot; is invoked on the contained object after 2 ranges are merged.</p>
<p>For instance, if &quot;$obj_a&quot; eq &quot;$obj_b&quot;:</p>

<pre> original range is            : [1-4,obj_a],[5-9,obj_b]
 consolidate(0,1,\&amp;set) yields: [1-9,obj_a]
</pre>
<p>And &quot;consolidate&quot; performs this call:</p>

<pre> $set-&gt;(1,9,obj_a) ;
</pre>
<p>Consolidate the whole range when called without parameters.</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Toby Everett, teverett@alascom.att.com</li> <li>Dominique Dumont, ddumont@cpan.org</li>
</ul>
<p>Copyright (c) 2000 Toby Everett. Copyright (c) 2003-2004,2014,2020 Dominique Dumont. All rights reserved. This program is free software.</p>
<p>This module is distributed under the Artistic 2.0 License. See https://www.perlfoundation.org/artistic-license-20.html</p>
