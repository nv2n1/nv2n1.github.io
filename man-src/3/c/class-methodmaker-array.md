---
title: "Class::MethodMaker::array(3)"
name: "class-methodmaker-array"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-methodmaker-array/"
description: "Class::Method::array – Create methods for handling an array value."
---

<p>Class::Method::array – Create methods for handling an array value.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MethodMaker
    [ array =&gt; [qw/ x /] ];
  $instance-&gt;x;                # empty
  $instance-&gt;x(1, 1, 2, 3, 5, 8);
  $instance-&gt;x_count == 6;     # true
  $instance-&gt;x = (13, 21, 34);
  $instance-&gt;x_index(1) == 21; # true</code></pre><h2>DESCRIPTION</h2>
<p>Creates methods to handle array values in an object. For a component named &quot;x&quot;, by default creates methods &quot;x&quot;, &quot;x_reset&quot;, &quot;x_clear&quot;, &quot;x_isset&quot;, &quot;x_count&quot;, &quot;x_index&quot;, &quot;x_push&quot;, &quot;x_pop&quot;, &quot;x_unshift&quot;, &quot;x_shift&quot;, &quot;x_splice&quot;.</p>
<p>Methods available are:</p>
<p><i>&quot;*&quot;</i><i></i></p>
<p><i>Created by default.</i> This method returns the list of values stored in the slot. If any arguments are provided to this method, they <b>replace</b> the current list contents. In an array context it returns the values as an array and in a scalar context as a reference to an array. Note that this reference is no longer a direct reference to the storage, in contrast to Class::MethodMaker v1. This is to protect encapsulation. See x_ref if you need that functionality (and are prepared to take the associated risk.) This function no longer auto-expands arrayrefs input as arguments, since that makes it awkward to set individual values to arrayrefs. See x_setref for that functionality.</p>
<p>If a default value is in force, then that value will be auto-vivified (and therefore set) for each otherwise <i>unset</i> (not <i>not defined</i>) value up to the array max (so new items will not be appended)</p>
<p><i>*_reset</i><i></i></p>
<p><i>Created by default.</i> Called without an argument, this resets the component as a whole; deleting any associated storage, and returning the component to its default state. Normally, this means that *_isset will return false, and &quot;*&quot; will return undef. If &quot;-default&quot; is in effect, then the component will be set to the default value, and *_isset will return true. If &quot;-default_ctor&quot; is in effect, then the default subr will be invoked, and its return value used to set the value of the component, and *_isset will return true.</p>
<p>If called with arguments, these arguments are treated as indexes into the component, and the individual elements thus referenced are reset (their storage deleted, so that *_isset(n) will return false for appropriate <i>n</i>, except where &quot;-default&quot; or &quot;-default_ctor&quot; are in force, as above). As with perl arrays, resetting the highest set value implicitly decreases the count (but x_reset(n) never unsets the aggregate itself, even if all the elements are not set).</p>
<p><i>*_clear</i><i></i></p>

<pre>  package MyClass;
  use Class::MethodMaker
    [ scalar =&gt; [{'*_clear' =&gt; '*_clear'}, 'a'],
      new    =&gt; new, ];
  package main;
  my $m = MyClass-&gt;new;
  $m-&gt;a(5);
  $a = $m-&gt;a;       # 5
  $x = $m-&gt;a_isset; # true
  $m-&gt;a_clear;
  $a = $m-&gt;a;       # *undef*
  $x = $m-&gt;a_isset; # true
</pre>
<p><i>Created on request</i>. A shorthand for setting to undef. Note that the component will be set to undef, not reset, so *_isset will return true.</p>
<p><i>*_isset</i><i></i></p>
<p><i>Created by default.</i> Whether the component is currently set. This is different from being defined; initially, the component is not set (and if read, will return undef); it can be set to undef (which is a set value, which also returns undef). Having been set, the only way to unset the component is with &lt;*_reset&gt;.</p>
<p>If a default value is in effect, then &lt;*_isset&gt; will always return true.</p>
<p>*_isset() tests the component as a whole. *_isset(a) tests the element indexed by <i>a</i>. &quot;*_isset(a,b)&quot; tests the elements indexed by <i>a</i>, <i>b</i>, and returns the logical conjunction (<i>and</i>) of the tests.</p>
<p><i>*_count</i><i></i></p>
<p><i>Created by default.</i> Returns the number of elements in this component. This is not affected by presence (or lack) of a &quot;default&quot; (or &quot;default_ctor&quot;). Returns &quot;undef&quot; if whole component not set (as per *_isset).</p>
<p><i>*_index</i><i></i></p>
<p><i>Created by default.</i> Takes a list of indices, returns a list of the corresponding values.</p>
<p>If a default (or a default ctor) is in force, then a lookup by index will vivify &amp; set to the default the respective elements (and therefore the aggregate data-structure also, if it's not already).</p>
<p>Beware of a bug in perl 5.6.1 that will sometimes invent values in previously unset slots of arrays that previously contained a value. So, vivifying a value (e.g. by <b>x_index</b>(2)) where <b>x_index</b>(1) was previously unset might cause <b>x_index</b>(1) to be set spuriously. This is fixed in 5.8.0.</p>
<p><i>*_push</i><i></i></p>
<p><i>Created by default.</i> Push item(s) onto the end of the list. No return value.</p>
<p><i>*_pop</i><i></i></p>
<p><i>Created by default.</i> Given a number, pops that many items off the end of the list, and returns them (as a ref in scalar context, as a list in list context). Without an arg, always returns a single element. Given a number, returns them in array order (not in reverse order as multiple pops would).</p>
<p><i>*_unshift</i><i></i></p>
<p><i>Created by default.</i> Push item(s) onto the start of the list. No return value.</p>
<p><i>*_shift</i><i></i></p>
<p><i>Created by default.</i> Given a number, shifts that many items off the start of the list, and returns them (as a ref in scalar context, as a list in list context). Without an arg, always returns a single element. Given a number, returns them in array order.</p>
<p><i>*_splice</i><i></i></p>
<p><i>Created by default.</i> Arguments as for perldoc perlfunc splice. Returns an arrayref in scalar context (even if a single item is spliced), and a list in list context.</p>
<p><i>*_get</i><i></i></p>
<p><i>Created on request</i>. Retrieves the value of the component without setting (ignores any arguments passed).</p>
<p><i>*_set</i><i></i></p>

<pre>  @n = $x-&gt;a; # (1,2,3)
  $x-&gt;a_set(1=&gt;4,3=&gt;7);
  @n = $x-&gt;a; # (1,4,3,7)
</pre>
<p><i>Created by default.</i> Takes a list, treated as pairs of index =&gt; value; each given index is set to the corresponding value. No return.</p>
<p>If two arguments are given, of which the first is an arrayref, then it is treated as a list of indices of which the second argument (which must also be an arrayref) are the corresponding values. Thus the following two commands are equivalent:</p>

<pre>  $x-&gt;a_set(1=&gt;4,3=&gt;7);
  $x-&gt;a_set([1,3],[4,7]);
</pre>
