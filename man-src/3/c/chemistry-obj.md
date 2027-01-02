---
title: "Chemistry::Obj(3)"
name: "chemistry-obj"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-obj/"
description: "Chemistry::Obj – Abstract chemistry object"
---

<p>Chemistry::Obj – Abstract chemistry object</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyObj;
    use base "Chemistry::Obj";
    Chemistry::Obj::accessor('color', 'flavor');
    package main;
    my $obj = MyObj-&gt;new(name =&gt; 'bob', color =&gt; 'red');
    $obj-&gt;attr(size =&gt; 42);
    $obj-&gt;color('blue');
    my $color = $obj-&gt;color;
    my $size = $obj-&gt;attr('size');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements some generic methods that are used by Chemistry::Mol, Chemistry::Atom, Chemistry::Bond, Chemistry::File, etc.</p> <h3>Common Attributes</h3>
<p>There are some common attributes that may be found in molecules, bonds, and atoms, such as id, name, and type. They are all accessed through the methods of the same name. For example, to get the id, call &quot;$obj-&gt;id&quot;; to set the id, call &quot;$obj-&gt;id('new_id')&quot;.</p>
<dl> 
<dt>id</dt> 
<dd>Objects should have a unique ID. The user has the responsibility for uniqueness if he assigns ids; otherwise a unique ID is assigned sequentially.</dd> 
<dt>name</dt> 
<dd>An arbitrary name for an object. The name doesn't need to be unique.</dd> 
<dt>type</dt> 
<dd>The interpretation of this attribute is not specified here, but it's typically used for bond orders and atom types.</dd> 
<dt>attr</dt> 
<dd>A space where the user can store any kind of information about the object. The accessor method for attr expects the attribute name as the first parameter, and (optionally) the new value as the second parameter. It can also take a hash or hashref with several attributes. Examples:  <pre>    $color = $obj-&gt;attr('color');
    $obj-&gt;attr(color =&gt; 'red');
    $obj-&gt;attr(color =&gt; 'red', flavor =&gt; 'cherry');
    $obj-&gt;attr({color =&gt; 'red', flavor =&gt; 'cherry'});
    </pre> </dd>
</dl> <h2>OTHER METHODS</h2>
<dl> 
<dt>$obj-&gt;del_attr($attr_name)</dt> 
<dd>Delete an attribute.</dd> 
<dt>$class-&gt;new(name =&gt; value, name =&gt; value...)</dt> 
<dd>Generic object constructor. It will automatically call each &quot;name&quot; method with the parameter &quot;value&quot;. For example,  <pre>    $bob = Chemistry::Obj-&gt;new(name =&gt; 'bob', attr =&gt; {size =&gt; 42});
    </pre> <p>is equivalent to</p>  <pre>    $bob = Chemistry::Obj-&gt;new;
    $bob-&gt;name('bob');
    $bob-&gt;attr({size =&gt; 42});
    </pre> </dd>
</dl> <h2>OPERATOR OVERLOADING</h2>
<p>Chemistry::Obj overloads a couple of operators for convenience.</p>
<dl> 
<dt>&quot;&quot;</dt> 
<dd>The stringification operator. Stringify an object as its id. For example, If an object $obj has the id 'a1', print &quot;$obj&quot; will print 'a1' instead of something like 'Chemistry::Obj=HASH(0x810bbdc)'. If you really want to get the latter, you can call overload::StrVal($obj). See overload for details.</dd> 
<dt>cmp</dt> 
<dd>Compare objects by ID. This automatically overloads &quot;eq&quot;, &quot;ne&quot;, &quot;lt&quot;, &quot;le&quot;, &quot;gt&quot;, and &quot;ge&quot; as well. For example, &quot;$obj1 eq $obj2&quot; returns true if both objects have the same id, even if they are different objects with different memory addresses. In contrast, &quot;$obj1 == $obj2&quot; will return true only if $obj1 and $obj2 point to the same object, with the same memory address.</dd>
</dl> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-Mol&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Atom, Chemistry::Bond, Chemistry::Mol</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
