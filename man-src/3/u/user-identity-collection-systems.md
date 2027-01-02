---
title: "User::Identity::Collection::Systems(3)"
name: "user-identity-collection-systems"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-identity-collection-systems/"
description: "User::Identity::Collection::Systems – a collection of system descriptions"
---

<p>User::Identity::Collection::Systems – a collection of system descriptions</p> <h2>INHERITANCE</h2>
<pre> User::Identity::Collection::Systems
   is a User::Identity::Collection
   is a User::Identity::Item
</pre>  <h2>DESCRIPTION</h2>
<p>This &quot;User::Identity::Collection::Systems&quot; object maintains a set User::Identity::System objects, each describing a login for the user on some system.</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Collection.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in User::Identity::Collection.</p>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in User::Identity::Collection</dd> 
<dt>overload: <b>@{}</b> array dereference</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in User::Identity::Collection</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Collection.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Collection.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>   <pre> -Option     --Defined in                --Default
  description  User::Identity::Item        undef
  item_type    User::Identity::Collection  User::Identity::System
  name         User::Identity::Item        'systems'
  parent       User::Identity::Item        undef
  roles        User::Identity::Collection  undef
    </pre> </dd>
</dl> <dl> 
<dt>description =&gt; STRING</dt> 
 
<dt>item_type =&gt; CLASS</dt> 
 
<dt>name =&gt; STRING</dt> 
 
<dt>parent =&gt; OBJECT</dt> 
 
<dt>roles =&gt; $role|\@roles</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Collection.</p>
<dl> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>itemType</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Collection</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>roles</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Collection</dd>
</dl> <h3>Collections</h3>
<p>Extends &quot;Collections&quot; in User::Identity::Collection.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>($collection, $role)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>addCollection</b>( $object | &lt;[$type], %options&gt; )</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>collection</b>($name)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>parent</b>( [$parent] )</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>removeCollection</b>($object|$name)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$any-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>user</b>()</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd>
</dl> <h3>Maintaining roles</h3>
<p>Extends &quot;Maintaining roles&quot; in User::Identity::Collection.</p>
<dl> 
<dt>$obj-&gt;<b>addRole</b>($role|([$name], %options))</dt> 
<dd>Inherited, see &quot;Maintaining roles&quot; in User::Identity::Collection</dd> 
<dt>$obj-&gt;<b>removeRole</b>($role|$name)</dt> 
<dd>Inherited, see &quot;Maintaining roles&quot; in User::Identity::Collection</dd> 
<dt>$obj-&gt;<b>renameRole</b>( &lt;$role|$oldname&gt;, $newname )</dt> 
<dd>Inherited, see &quot;Maintaining roles&quot; in User::Identity::Collection</dd> 
<dt>$obj-&gt;<b>sorted</b>()</dt> 
<dd>Inherited, see &quot;Maintaining roles&quot; in User::Identity::Collection</dd>
</dl> <h3>Searching</h3>
<p>Extends &quot;Searching&quot; in User::Identity::Collection.</p>
<dl> 
<dt>$obj-&gt;<b>find</b>($name|CODE|undef)</dt> 
<dd>Inherited, see &quot;Searching&quot; in User::Identity::Collection</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot create a $type to add this to my collection.</dt> 
<dd>Some options are specified to create a $type object, which is native to this collection. However, for some reason this failed. Cast by addRole()</dd> 
<dt>Error: cannot load collection module for $type ($class): $@</dt> 
<dd>Either the specified $type does not exist, or that module named $class returns compilation errors. If the type as specified in the warning is not the name of a package, you specified a nickname which was not defined. Maybe you forgot the 'require' the package which defines the nickname. Cast by addCollection()</dd> 
<dt>Error: cannot rename $from into $to: already exists.</dt> 
<dd>Cast by renameRole()</dd> 
<dt>Error: cannot rename $from into $to: doesn't exist.</dt> 
<dd>Cast by renameRole()</dd> 
<dt>Error: nvalid collection $name.</dt> 
<dd>The collection with $name does not exist and can not be created. Cast by add()</dd> 
<dt>Error: this $object is not a collection.</dt> 
<dd>Cast by addCollection()</dd> 
<dt>Error: wrong type of role for $collection: requires a $expect but got a $type.</dt> 
<dd>Each $collection groups sets of roles of one specific type ($expect). You cannot add objects of a different $type. Cast by addRole()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of User-Identity version 4.00, built on December 12, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2003-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
