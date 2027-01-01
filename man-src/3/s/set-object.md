---
title: "Set::Object(3)"
name: "set-object"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-object/"
description: "Set::Object – set of objects and strings"
---

<p>Set::Object – set of objects and strings</p> <h2>SYNOPSIS</h2>
<pre><code>  use Set::Object qw(set);
  my $set = set();            # or Set::Object-&gt;new()
  $set-&gt;insert(@thingies);
  $set-&gt;remove(@thingies);
  @items = @$set;             # or $set-&gt;members for the unsorted array
  $union = $set1 + $set2;
  $intersection = $set1 * $set2;
  $difference = $set1 - $set2;
  $symmetric_difference = $set1 % $set2;
  print "set1 is a proper subset of set2"
      if $set1 &lt; $set2;
  print "set1 is a subset of set2"
      if $set1 &lt;= $set2;
  # common idiom - iterate over any pure Perl structure
  use Set::Object qw(reftype);
  my @stack = $root;
  my $seen = Set::Object-&gt;new(@stack);
  while (my $object = pop @stack) {
      if (reftype $object eq "HASH") {
          # do something with hash members
          # add the new nodes to the stack
          push @stack, grep { ref $_ &amp;&amp; $seen-&gt;insert($_) }
              values %$object;
      }
      elsif (reftype $object eq "ARRAY") {
          # do something with array members
          # add the new nodes to the stack
          push @stack, grep { ref $_ &amp;&amp; $seen-&gt;insert($_) }
              @$object;
      }
      elsif (reftype $object =~ /SCALAR|REF/) {
          push @stack, $$object
              if ref $$object &amp;&amp; $seen-&gt;insert($$object);
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements a set of objects, that is, an unordered collection of objects without duplication.</p>
<p>The term <i>objects</i> is applied loosely - for the sake of Set::Object, anything that is a reference is considered an object.</p>
<p>Set::Object 1.09 and later includes support for inserting scalars (including the empty string, but excluding &quot;undef&quot;) as well as objects. This can be thought of as (and is currently implemented as) a degenerate hash that only has keys and no values. Unlike objects placed into a Set::Object, scalars that are inserted will be flattened into strings, so will lose any magic (eg, tie) or other special bits that they went in with; only strings come out.</p> <h2>CONSTRUCTORS</h2> <h3>Set::Object-&gt;new( [<i>list</i>] )</h3>
<p>Return a new &quot;Set::Object&quot; containing the elements passed in <i>list</i>.</p> <h3>set(@members)</h3>
<p>Return a new &quot;Set::Object&quot; filled with @members. You have to explicitly import this method.</p>
<p><b>New in Set::Object 1.22</b>: this function is now called as a method to return new sets the various methods that return a new set, such as &quot;-&gt;intersection&quot;, &quot;-&gt;union&quot;, etc and their overloaded counterparts. The default method always returns &quot;Set::Object&quot; objects, preserving previous behaviour and not second guessing the nature of your derived Set::Object class.</p> <h3>weak_set()</h3>
<p>Return a new &quot;Set::Object::Weak&quot;, filled with @members. You have to explicitly import this method.</p> <h2>INSTANCE METHODS</h2> <h3>insert( [<i>list</i>] )</h3>
<p>Add items to the &quot;Set::Object&quot;.</p>
<p>Adding the same object several times is not an error, but any &quot;Set::Object&quot; will contain at most one occurrence of the same object.</p>
<p>Returns the number of elements that were actually added. As of Set::Object 1.23, &quot;undef&quot; will not insert.</p> <h3>includes( [<i>list</i>] )</h3> <h3>has( [<i>list</i>] )</h3> <h3>contains( [<i>list</i>] )</h3>
<p>Return &quot;true&quot; if <b>all</b> the objects in <i>list</i> are members of the &quot;Set::Object&quot;. <i>list</i> may be empty, in which case &quot;true&quot; is always returned.</p>
<p>As of Set::Object 1.23, &quot;undef&quot; will never appear to be present in any set (even if the set contains the empty string). Prior to 1.23, there would have been a run-time warning.</p> <h3>member( [<i>item</i>] )</h3> <h3>element( [<i>item</i>] )</h3>
<p>Like &quot;includes&quot;, but takes a single item to check and returns that item if the value is found, rather than just a true value.</p> <h3>members</h3> <h3>elements</h3>
<p>Return the objects contained in the &quot;Set::Object&quot; in random (hash) order.</p>
<p>Note that the elements of a &quot;Set::Object&quot; in list context are returned sorted - @$set - so using the &quot;members&quot; method is much faster.</p> <h3>size</h3>
<p>Return the number of elements in the &quot;Set::Object&quot;.</p> <h3>remove( [<i>list</i>] )</h3> <h3>delete( [<i>list</i>] )</h3>
<p>Remove objects from a &quot;Set::Object&quot;.</p>
<p>Removing the same object more than once, or removing an object absent from the &quot;Set::Object&quot; is not an error.</p>
<p>Returns the number of elements that were actually removed.</p>
<p>As of Set::Object 1.23, removing &quot;undef&quot; is safe (but having an &quot;undef&quot; in the passed in list does not increase the return value, because it could never be in the set)</p> <h3>weaken</h3>
<p>Makes all the references in the set &quot;weak&quot; - that is, they do not increase the reference count of the object they point to, just like Scalar::Util's &quot;weaken&quot; function.</p>
<p>This was introduced with Set::Object 1.16, and uses a brand new type of magic. <b>Use with caution</b>. If you get segfaults when you use &quot;weaken&quot;, please reduce your problem to a test script before submission.</p>
<p><b>New:</b> as of Set::Object 1.19, you may use the &quot;weak_set&quot; function to make weak sets, or &quot;Set::Object::Weak-&gt;new&quot;, or import the &quot;set&quot; constructor from &quot;Set::Object::Weak&quot; instead. See Set::Object::Weak for more.</p>
<p><b>Note to people sub-classing </b><b>&quot;Set::Object&quot;</b><b>:</b> this method re-blesses the invocant to &quot;Set::Object::Weak&quot;. Override the method &quot;weak_pkg&quot; in your sub-class to control this behaviour.</p> <h3>is_weak</h3>
<p>Returns a true value if this set is a weak set.</p> <h3>strengthen</h3>
<p>Turns a weak set back into a normal one.</p>
<p><b>Note to people sub-classing </b><b>&quot;Set::Object&quot;</b><b>:</b> this method re-blesses the invocant to &quot;Set::Object&quot;. Override the method &quot;strong_pkg&quot; in your sub-class to control this behaviour.</p> <h3>invert( [<i>list</i>] )</h3>
<p>For each item in <i>list</i>, it either removes it or adds it to the set, so that a change is always made.</p>
<p>Also available as the overloaded operator &quot;/&quot;, in which case it expects another set (or a single scalar element), and returns a new set that is the original set with all the second set's items inverted.</p> <h3>clear</h3>
<p>Empty this &quot;Set::Object&quot;.</p> <h3>as_string</h3>
<p>Return a textual Smalltalk-ish representation of the &quot;Set::Object&quot;. Also available as overloaded operator &quot;&quot;.</p> <h3>equal( <i>set</i> )</h3>
<p>Returns a true value if <i>set</i> contains exactly the same members as the invocant.</p>
<p>Also available as overloaded operator &quot;==&quot; (or &quot;eq&quot;).</p> <h3>not_equal( <i>set</i> )</h3>
<p>Returns a false value if <i>set</i> contains exactly the same members as the invocant.</p>
<p>Also available as overloaded operator &quot;!=&quot; (or &quot;ne&quot;).</p> <h3>intersection( [<i>list</i>] )</h3>
<p>Return a new &quot;Set::Object&quot; containing the intersection of the &quot;Set::Object&quot;s passed as arguments.</p>
<p>Also available as overloaded operator &quot;*&quot;.</p> <h3>union( [<i>list</i>] )</h3>
<p>Return a new &quot;Set::Object&quot; containing the union of the &quot;Set::Object&quot;s passed as arguments.</p>
<p>Also available as overloaded operator &quot;+&quot;.</p> <h3>difference ( <i>set</i> )</h3>
<p>Return a new &quot;Set::Object&quot; containing the members of the first (invocant) set with the passed &quot;Set::Object&quot;s' elements removed.</p>
<p>Also available as overloaded operator &quot;-&quot;.</p> <h3>unique ( <i>set</i> )</h3> <h3>symmetric_difference ( <i>set</i> )</h3>
<p>Return a new &quot;Set::Object&quot; containing the members of all passed sets (including the invocant), with common elements removed. This will be the opposite (complement) of the <i>intersection</i> of the two sets.</p>
<p>Also available as overloaded operator &quot;%&quot;.</p> <h3>subset( <i>set</i> )</h3>
<p>Return &quot;true&quot; if this &quot;Set::Object&quot; is a subset of <i>set</i>.</p>
<p>Also available as operator &quot;&lt;=&quot;.</p> <h3>proper_subset( <i>set</i> )</h3>
<p>Return &quot;true&quot; if this &quot;Set::Object&quot; is a proper subset of <i>set</i> Also available as operator &quot;&lt;&quot;.</p> <h3>superset( <i>set</i> )</h3>
<p>Return &quot;true&quot; if this &quot;Set::Object&quot; is a superset of <i>set</i>. Also available as operator &quot;&gt;=&quot;.</p> <h3>proper_superset( <i>set</i> )</h3>
<p>Return &quot;true&quot; if this &quot;Set::Object&quot; is a proper superset of <i>set</i> Also available as operator &quot;&gt;&quot;.</p> <h3>is_null( <i>set</i> )</h3>
<p>Returns a true value if this set does not contain any members, that is, if its size is zero.</p> <h2>Set::Scalar compatibility methods</h2>
<p>By and large, Set::Object is not and probably never will be feature-compatible with Set::Scalar; however the following functions are provided anyway.</p> <h3>compare( <i>set</i> )</h3>
<p>returns one of:</p>

<pre>  &quot;proper intersect&quot;
  &quot;proper subset&quot;
  &quot;proper superset&quot;
  &quot;equal&quot;
  &quot;disjoint&quot;
</pre> <h3>is_disjoint( <i>set</i> )</h3>
<p>Returns a true value if the two sets have no common items.</p> <h3>as_string_callback( <i>set</i> )</h3>
<p>Allows you to define a custom stringify function. This is only a class method. If you want anything fancier than this, you should sub-class Set::Object.</p> <h2>FUNCTIONS</h2>
<p>The following functions are defined by the Set::Object XS code for convenience; they are largely identical to the versions in the Scalar::Util module, but there are a couple that provide functions not catered to by that module.</p>
<p>Please use the versions in Scalar::Util in preference to these functions. In fact, if you use these functions in your production code then you may have to rewrite it some day. They are retained only because they are &quot;mostly harmless&quot;.</p>
<dl> 
<dt><b>blessed</b></dt> 
<dd><b>Do not use in production code</b> <p>Returns a true value if the passed reference (RV) is blessed. See also Acme::Holy.</p> </dd> 
<dt><b>reftype</b></dt> 
<dd><b>Do not use in production code</b> <p>A bit like the perl built-in &quot;ref&quot; function, but returns the <i>type</i> of reference; ie, if the reference is blessed then it returns what &quot;ref&quot; would have if it were not blessed. Useful for &quot;seeing through&quot; blessed references.</p> </dd> 
<dt><b>refaddr</b></dt> 
<dd><b>Do not use in production code</b> <p>Returns the memory address of a scalar. <b>Warning</b>: this is <i>not</i> guaranteed to be unique for scalars created in a program; memory might get re-used!</p> </dd> 
<dt><b>is_int</b>, <b>is_string</b>, <b>is_double</b></dt> 
<dd><b>Do not use in production code</b> <p>A quick way of checking the three bits on scalars - IOK (is_int), NOK (is_double) and POK (is_string). Note that the exact behaviour of when these bits get set is not defined by the perl API.</p> <p>This function returns the &quot;p&quot; versions of the macro (SvIOKp, etc); use with caution.</p> </dd> 
<dt><b>is_overloaded</b></dt> 
<dd><b>Do not use in production code</b> <p>A quick way to check if an object has overload magic on it.</p> </dd> 
<dt><b>ish_int</b></dt> 
<dd><b>Deprecated and will be removed in 2014</b> <p>This function returns true, if the value it is passed looks like it <i>already is</i> a representation of an <i>integer</i>. This is so that you can decide whether the value passed is a hash key or an array index.</p> </dd> 
<dt><b>is_key</b></dt> 
<dd><b>Deprecated and will be removed in 2014</b> <p>This function returns true, if the value it is passed looks more like an <i>index</i> to a collection than a <i>value</i> of a collection. Similar to the looks_like_number internal function, but weird. Avoid.</p> </dd> 
<dt><b>get_magic</b></dt> 
<dd><b>Do not use in production code</b> <p>Pass to a scalar, and get the magick wand (&quot;mg_obj&quot;) used by the weak set implementation. The return will be a list of integers which are pointers to the actual &quot;ISET&quot; structure. Whatever you do don't change the array :). This is used only by the test suite, and if you find it useful for something then you should probably conjure up a test suite and send it to me, otherwise it could get pulled.</p> </dd>
</dl> <h2>CLASS METHODS</h2>
<p>These class methods are probably only interesting to those sub-classing &quot;Set::Object&quot;.</p>
<dl> 
<dt>strong_pkg</dt> 
<dd>When a set that was already weak is strengthened using &quot;-&gt;strengthen&quot;, it gets re-blessed into this package.</dd> 
<dt>weak_pkg</dt> 
<dd>When a set that was NOT already weak is weakened using &quot;-&gt;weaken&quot;, it gets re-blessed into this package.</dd> 
<dt>tie_array_pkg</dt> 
<dd>When the object is accessed as an array, tie the array into this package.</dd> 
<dt>tie_hash_pkg</dt> 
<dd>When the object is accessed as a hash, tie the hash into this package.</dd>
</dl> <h2>SERIALIZATION</h2>
<p>It is possible to serialize &quot;Set::Object&quot; objects via Storable and duplicate via &quot;dclone&quot;; such support was added in release 1.04. As of &quot;Set::Object&quot; version 1.15, it is possible to freeze scalar items, too.</p>
<p>However, the support for freezing scalar items introduced a backwards incompatibility. Earlier versions than 1.15 will &quot;thaw&quot; sets frozen using Set::Object 1.15 and later as a set with one item - an array that contains the actual members.</p>
<p>Additionally, version 1.15 had a bug that meant that it would not detect &quot;freeze&quot; protocol upgrades, instead reverting to pre-1.15 behaviour.</p>
<p>&quot;Set::Object&quot; 1.16 and above are capable of dealing correctly with all serialized forms, as well as correctly aborting if a &quot;newer&quot; &quot;freeze&quot; protocol is detected during &quot;thaw&quot;.</p> <h2>PERFORMANCE</h2>
<p>The following benchmark compares &quot;Set::Object&quot; with using a hash to emulate a set-like collection (this is an old benchmark, but still holds true):</p>

<pre>   use Set::Object;
   package Obj;
   sub new { bless { } }
   @els = map { Obj-&gt;new() } 1..1000;
   require Benchmark;
   Benchmark::timethese(100, {
      'Control' =&gt; sub { },
      'H insert' =&gt; sub { my %h = (); @h{@els} = @els; },
      'S insert' =&gt; sub { my $s = Set::Object-&gt;new(); $s-&gt;insert(@els) },
      } );
   %gh = ();
   @gh{@els} = @els;
   $gs = Set::Object-&gt;new(@els);
   $el = $els[33];
   Benchmark::timethese(100_000, {
           'H lookup' =&gt; sub { exists $gh{33} },
           'S lookup' =&gt; sub { $gs-&gt;includes($el) }
      } );
</pre>
<p>On my computer the results are:</p>

<pre>   Benchmark: timing 100 iterations of Control, H insert, S insert...
      Control:  0 secs ( 0.01 usr  0.00 sys =  0.01 cpu)
               (warning: too few iterations for a reliable count)
     H insert: 68 secs (67.81 usr  0.00 sys = 67.81 cpu)
     S insert:  9 secs ( 8.81 usr  0.00 sys =  8.81 cpu)
   Benchmark: timing 100000 iterations of H lookup, S lookup...
     H lookup:  7 secs ( 7.14 usr  0.00 sys =  7.14 cpu)
     S lookup:  6 secs ( 5.94 usr  0.00 sys =  5.94 cpu)
</pre>
<p>This benchmark compares the unsorted members method, against the sorted @$ list context.</p>

<pre>   perl -MBenchmark -mList::Util -mSet::Object -e'
   $set = Set::Object::set (List::Util::shuffle(1..1000));
   Benchmark::timethese(-3, {
      &quot;Slow \@\$set       &quot; =&gt; sub { $i++ for @$set; },
      &quot;Fast set-&gt;members&quot; =&gt; sub { $i++ for $set-&gt;members(); },
      });'
    Benchmark: running Fast set-&gt;members, Slow @$set        for at least 3 CPU seconds...
    Fast set-&gt;members:  4 wallclock secs ( 3.17 usr +  0.00 sys =  3.17 CPU) @ 9104.42/s (n=28861)
    Slow @$set       :  4 wallclock secs ( 3.23 usr +  0.00 sys =  3.23 CPU) @ 1689.16/s (n=5456)
</pre> <h2>THREAD SAFETY</h2>
<p>This module is not thread-safe.</p> <h2>AUTHOR</h2>
<p>Original Set::Object module by Jean-Louis Leroy, &lt;jll@skynet.be&gt;</p>
<p>Set::Scalar compatibility, XS debugging, weak references support courtesy of Sam Vilain, &lt;samv@cpan.org&gt;.</p>
<p>New maintainer is Reini Urban &lt;rurban@cpan.org&gt;. Patches against &lt;https://github.com/rurban/Set-Object/&gt; please. Tickets at RT &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Set-Object&gt;</p> <h2>LICENCE</h2>
<p>Copyright (c) 1998-1999, Jean-Louis Leroy. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the terms of the Perl Artistic License, either the original, or at your option, any later version.</p>
<p>Portions Copyright (c) 2003 - 2005, Sam Vilain. Same license.</p>
<p>Portions Copyright (c) 2006, 2007, Catalyst IT (NZ) Limited. This module is free software. It may be used, redistributed and/or modified under the terms of the Perl Artistic License</p>
<p>Portions Copyright (c) 2013, cPanel. Same license. Portions Copyright (c) 2020, Reini Urban. Same license.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-perltie/">perltie</a></b>(1), Set::Scalar, overload</p>
