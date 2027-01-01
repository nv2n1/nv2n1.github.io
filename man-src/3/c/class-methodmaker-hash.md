---
title: "Class::MethodMaker::hash(3)"
name: "class-methodmaker-hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-methodmaker-hash/"
description: "Class::Method::hash – Create methods for handling a hash value."
---

<p>Class::Method::hash – Create methods for handling a hash value.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MethodMaker
    [ hash =&gt; [qw/ x /] ];
  $instance-&gt;x;                 # empty
  $instance-&gt;x(a =&gt; 1, b =&gt; 2, c =&gt; 3);
  $instance-&gt;x_count == 3;      # true
  $instance-&gt;x = (b =&gt; 5, d =&gt; 8); # Note this *replaces* the hash,
                                   # not adds to it
  $instance-&gt;x_index('b') == 5; # true
  $instance-&gt;x_exists('c');     # false
  $instance-&gt;x_exists('d');     # true</code></pre><h2>DESCRIPTION</h2>
<p>Creates methods to handle hash values in an object. For a component named &quot;x&quot;, by default creates methods &quot;x&quot;, &quot;x_reset&quot;, &quot;x_clear&quot;, &quot;x_isset&quot;, &quot;x_count&quot;, &quot;x_index&quot;, &quot;x_keys&quot;, &quot;x_values&quot;, &quot;x_each&quot;, &quot;x_exists&quot;, &quot;x_delete&quot;, &quot;x_set&quot;, &quot;x_get&quot;.</p>
<p>Methods available are:</p>
<p><i>&quot;*&quot;</i><i></i></p>
<p><i>Created by default</i>. This method returns the list of keys and values stored in the slot (they are returned pairwise, i.e., key, value, key, value; as with perl hashes, no order of keys is guaranteed). If any arguments are provided to this method, they <b>replace</b> the current hash contents. In an array context it returns the keys, values as an array and in a scalar context as a hash-reference. Note that this reference is no longer a direct reference to the storage, in contrast to Class::MethodMaker v1. This is to protect encapsulation. See x_ref if you need that functionality (and are prepared to take the associated risk.)</p>
<p>If a single argument is provided that is an arrayref or hashref, it is expanded and its contents used in place of the existing contents. This is a more efficient passing mechanism for large numbers of values.</p>
<p><i>*_reset</i><i></i></p>
<p><i>Created by default</i>. Called without an argument, this resets the component as a whole; deleting any associated storage, and returning the component to its default state. Normally, this means that <i>*_isset</i> will return false, and <i>*</i> will return undef. If &quot;-default&quot; is in effect, then the component will be set to the default value, and <i>*_isset</i> will return true. If &quot;-default_ctor&quot; is in effect, then the default subr will be invoked, and its return value used to set the value of the component, and <i>*_isset</i> will return true.</p>
<p>If called with arguments, these arguments are treated as indexes into the component, and the individual elements thus referenced are reset (their storage deleted, so that <i>*_isset(n)</i> will return false for appropriate <i>n</i>, except where &quot;-default&quot; or &quot;-default_ctor&quot; are in force, as above). As with perl arrays, resetting the highest set value implicitly decreases the count (but x_reset(n) never unsets the aggregate itself, even if all the elements are not set).</p>
<p><i>*_clear</i><i></i></p>
<p><i>Created by default</i>. Empty the component of all elements, but without deleting the storage itself.</p>
<p>If given a list of keys, then the elements <i>that exist</i> indexed by those keys are set to undef (but not deleted).</p>
<p>Note the very different semantics: &quot;$x-&gt;a_clear('b')&quot; sets the value of &quot;b&quot; in component 'a' to undef (if &quot;b&quot;) already exists (so &quot;$x-&gt;a_isset('b'))&quot; returns true), but &quot;$x-&gt;a_clear()&quot; deletes the element &quot;b&quot; from component 'a' (so &quot;$x-&gt;a_isset('b'))&quot; returns false).</p>
<p><i>*_isset</i><i></i></p>
<p><i>Created by default</i>. Whether the component is currently set. This is different from being defined; initially, the component is not set (and if read, will return undef); it can be set to undef (which is a set value, which also returns undef). Having been set, the only way to unset the component is with *_reset.</p>
<p>If a default value is in effect, then *_isset will always return true.</p>
<p><i>*</i><b><i>_isset()</i></b> tests the component as a whole. <i>*_isset(a)</i> tests the element indexed by <i>a</i>. <i>*_isset(a,b)</i> tests the elements indexed by <i>a</i>, <i>b</i>, and returns the logical conjunction (<i>and</i>) of the tests.</p>
<p><i>*_count</i><i></i></p>
<p><i>Created by default</i>. Returns the number of elements in this component. This is not affected by presence (or lack) of a &quot;default&quot; (or &quot;default_ctor&quot;). Returns &quot;undef&quot; if whole component not set (as per <i>*_isset</i>).</p>
<p><i>*_index</i><i></i></p>
<p><i>Created by default</i>. Takes a list of indices, returns a list of the corresponding values.</p>
<p>If a default (or a default ctor) is in force, then a lookup by index will vivify &amp; set to the default the respective elements (and therefore the aggregate data-structure also, if it's not already).</p>
<p><i>*_keys</i><i></i></p>
<p><i>Created by default</i>. The known keys, as a list in list context, as an arrayref in scalar context.</p>
<p>If you're expecting a count of the keys in scalar context, see <i>*_count</i>.</p>
<p><i>*_values</i><i></i></p>
<p><i>Created by default</i>. The known values, as a list in list context, as an arrayref in scalar context.</p>
<p><i>*_each</i><i></i></p>
<p><i>Created by default</i>. The next pair of key, value (as a list) from the hash.</p>
<p><i>*_exists</i><i></i></p>
<p><i>Created by default</i>. Takes any number of arguments, considers each as a key, and determines whether the key exists in the has. Returns the logical conjunction (<i>and</i>).</p>
<p><i>*_delete</i><i></i></p>
<p><i>Created by default</i>. This operates exactly like <i>*_reset</i>, except that calling this with no args does nothing. This is provided for orthogonality with the Perl &quot;delete&quot; operator, while <i>*_reset</i> is provided for orthogonality with other component types.</p>
<p><i>*_set</i><i></i></p>

<pre>  %n = $x-&gt;h; # (a=&gt;1,b=&gt;2,c=&gt;3) (in some order)
  $h-&gt;h_set(b=&gt;4,d=&gt;7);
  %n = $h-&gt;a; # (a=&gt;1,b=&gt;4,c=&gt;3,d=&gt;7) (in some order)
</pre>
<p><i>Created by default</i>. Takes a list, treated as pairs of index =&gt; value; each given index is set to the corresponding value. No return.</p>
<p>If two arguments are given, of which the first is an arrayref, then it is treated as a list of indices of which the second argument (which must also be an arrayref) are the corresponding values. Thus the following two commands are equivalent:</p>

<pre>  $x-&gt;a_set(b=&gt;4,d=&gt;7);
  $x-&gt;a_set(['b','d'],[4,7]);
</pre>
<p><i>*_get</i><i></i></p>
<p><i>Created by default</i>. Retrieves the value of the component without setting (ignores any arguments passed).</p>
