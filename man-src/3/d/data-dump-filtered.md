---
title: "Data::Dump::Filtered(3)"
name: "data-dump-filtered"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dump-filtered/"
description: "Data::Dump::Filtered – Pretty printing with filtering"
---

<p>Data::Dump::Filtered – Pretty printing with filtering</p> <h2>DESCRIPTION</h2>
<p>The following functions are provided:</p>
<dl> 
<dt>add_dump_filter( \&amp;filter )</dt> 
<dd>This registers a filter function to be used by the regular <b>Data::Dump::dump()</b> function. By default no filters are active. <p>Since registering filters has a global effect is might be more appropriate to use the <b>dump_filtered()</b> function instead.</p> </dd> 
<dt>remove_dump_filter( \&amp;filter )</dt> 
<dd>Unregister the given callback function as filter callback. This undoes the effect of add_filter.</dd> 
<dt>dump_filtered(..., \&amp;filter )</dt> 
<dd>Works like <b>Data::Dump::dump()</b>, but the last argument should be a filter callback function. As objects are visited the filter callback is invoked at it might influence how objects are dumped. <p>Any filters registered with <b>add_filter()</b> are ignored when this interface is invoked. Actually, passing &quot;undef&quot; as \&amp;filter is allowed and &quot;dump_filtered(..., undef)&quot; is the official way to force unfiltered dumps.</p> </dd>
</dl> <h3>Filter callback</h3>
<p>A filter callback is a function that will be invoked with 2 arguments; a context object and reference to the object currently visited. The return value should either be a hash reference or &quot;undef&quot;.</p>

<pre>    sub filter_callback {
        my($ctx, $object_ref) = @_;
        ...
        return { ... }
    }
</pre>
<p>If the filter callback returns &quot;undef&quot; (or nothing) then normal processing and formatting of the visited object happens. If the filter callback returns a hash it might replace or annotate the representation of the current object.</p> <h3>Filter context</h3>
<p>The context object provide methods that can be used to determine what kind of object is currently visited and where it's located. The context object has the following interface:</p>
<dl> 
<dt>$ctx-&gt;object_ref</dt> 
<dd>Alternative way to obtain a reference to the current object</dd> 
<dt>$ctx-&gt;class</dt> 
<dd>If the object is blessed this return the class. Returns &quot;&quot; for objects not blessed.</dd> 
<dt>$ctx-&gt;reftype</dt> 
<dd>Returns what kind of object this is. It's a string like &quot;SCALAR&quot;, &quot;ARRAY&quot;, &quot;HASH&quot;, &quot;CODE&quot;,...</dd> 
<dt>$ctx-&gt;is_ref</dt> 
<dd>Returns true if a reference was provided.</dd> 
<dt>$ctx-&gt;is_blessed</dt> 
<dd>Returns true if the object is blessed. Actually, this is just an alias for &quot;$ctx-&gt;class&quot;.</dd> 
<dt>$ctx-&gt;is_array</dt> 
<dd>Returns true if the object is an array</dd> 
<dt>$ctx-&gt;is_hash</dt> 
<dd>Returns true if the object is a hash</dd> 
<dt>$ctx-&gt;is_scalar</dt> 
<dd>Returns true if the object is a scalar (a string or a number)</dd> 
<dt>$ctx-&gt;is_code</dt> 
<dd>Returns true if the object is a function (aka subroutine)</dd> 
<dt>$ctx-&gt;container_class</dt> 
<dd>Returns the class of the innermost container that contains this object. Returns &quot;&quot; if there is no blessed container.</dd> 
<dt>$ctx-&gt;container_self</dt> 
<dd>Returns an textual expression relative to the container object that names this object. The variable $self in this expression is the container itself.</dd> 
<dt>$ctx-&gt;object_isa( $class )</dt> 
<dd>Returns TRUE if the current object is of the given class or is of a subclass.</dd> 
<dt>$ctx-&gt;container_isa( $class )</dt> 
<dd>Returns TRUE if the innermost container is of the given class or is of a subclass.</dd> 
<dt>$ctx-&gt;depth</dt> 
<dd>Returns how many levels deep have we recursed into the structure (from the original <b>dump_filtered()</b> arguments).</dd> 
<dt>$ctx-&gt;expr</dt> 
<dd></dd> 
<dt>$ctx-&gt;expr( $top_level_name )</dt> 
<dd>Returns an textual expression that denotes the current object. In the expression $var is used as the name of the top level object dumped. This can be overridden by providing a different name as argument.</dd>
</dl> <h3>Filter return hash</h3>
<p>The following elements has significance in the returned hash:</p>
<dl> 
<dt>dump =&gt; $string</dt> 
<dd>incorporate the given string as the representation for the current value</dd> 
<dt>object =&gt; $value</dt> 
<dd>dump the given value instead of the one visited and passed in as $object. Basically the same as specifying &quot;dump =&gt; Data::Dump::dump($value)&quot;.</dd> 
<dt>comment =&gt; $comment</dt> 
<dd>prefix the value with the given comment string</dd> 
<dt>bless =&gt; $class</dt> 
<dd>make it look as if the current object is of the given $class instead of the class it really has (if any). The internals of the object is dumped in the regular way. The $class can be the empty string to make Data::Dump pretend the object wasn't blessed at all.</dd> 
<dt>hide_keys =&gt; ['key1', 'key2',...]</dt> 
<dd></dd> 
<dt>hide_keys =&gt; \&amp;code</dt> 
<dd>If the $object is a hash dump is as normal but pretend that the listed keys did not exist. If the argument is a function then the function is called to determine if the given key should be hidden.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Dump</p>
