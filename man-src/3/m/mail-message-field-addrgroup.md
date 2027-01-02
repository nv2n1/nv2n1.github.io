---
title: "Mail::Message::Field::AddrGroup(3)"
name: "mail-message-field-addrgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field-addrgroup/"
description: "Mail::Message::Field::AddrGroup – A group of Mail::Message::Field::Address objects"
---

<p>Mail::Message::Field::AddrGroup – A group of Mail::Message::Field::Address objects</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field::AddrGroup
   is a User::Identity::Collection::Emails
   is a User::Identity::Collection
   is a User::Identity::Item
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $g = Mail::Message::Field::AddrGroup-&gt;new(name =&gt; 'name');
  my $a = Mail::Message::Field::Address-&gt;new(...);
  $g-&gt;addAddress($a);
  my $f = Mail::Message::Field::Addresses-&gt;new;
  $f-&gt;addGroup($g);</code></pre><h2>DESCRIPTION</h2>
<p>An address group collects a set of e-mail addresses (in this case they are Mail::Message::Field::Address objects).</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Collection::Emails.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in User::Identity::Collection::Emails.</p>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>Returns the <b>string()</b> value.</dd> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in User::Identity::Collection</dd> 
<dt>overload: <b>'@{}'</b> array dereference</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in User::Identity::Collection</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Collection::Emails.</p>
<dl> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Returns the address group as string. When no name is specified, it will only be a comma separated list of addresses. With a name, the groups name will be prepended and a semi-colon appended. When no addresses where included and there is no name, then &quot;undef&quot; is returned.</dd>
</dl> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Collection::Emails.</p>
<dl> 
<dt>$obj-&gt;<b>coerce</b>($object)</dt> 
<dd>Coerce an $object into a Mail::Message::Field::AddrGroup. Currently, you can only coerce User::Identity::Collection::Emails (which is the base class for this one) into this one.</dd> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in User::Identity::Collection::Emails</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Collection::Emails.</p>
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
<p>Extends &quot;Collections&quot; in User::Identity::Collection::Emails.</p>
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
<p>Extends &quot;Maintaining roles&quot; in User::Identity::Collection::Emails.</p>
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
<p>Extends &quot;Searching&quot; in User::Identity::Collection::Emails.</p>
<dl> 
<dt>$obj-&gt;<b>find</b>($name|CODE|undef)</dt> 
<dd>Inherited, see &quot;Searching&quot; in User::Identity::Collection</dd>
</dl> <h3>Addresses</h3>
<dl> 
<dt>$obj-&gt;<b>addAddress</b>(STRING|$address|%options)</dt> 
<dd>Add one e-mail address to the list which is maintained in the group. This is a wrapper around <b>addRole()</b> adding flexibility on how addresses are specified. An $address can be anything which is acceptable for <b>Mail::Message::Field::Address::coerce()</b> or a list of options which will create such an object. <p>» example: of adding an address to an address group</p>  <pre>  my @data = (full_name =&gt; &quot;Myself&quot;, address =&gt; 'me@tux.org');
  $group-&gt;addAddress(@data);
  my $addr = Mail::Message::Field::Address-&gt;new(@data);
  $group-&gt;addAddress(@data);
  my $ma = Mail::Address-&gt;new(...);
  $group-&gt;addAddress($ma);
    </pre> </dd> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Returns all addresses defined in this group. The addresses will be ordered alphabetically to make automated testing possible: roles are stored in a hash, so have an unpredictable order by default. <p>» example: getting all addresses from a group</p>  <pre>  my @addrs = $group-&gt;addresses;
  my @addrs = map $_-&gt;address, $self-&gt;roles; #same
    </pre> </dd>
</dl> <h3>Error handling</h3> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot coerce a $type into a $class.</dt> 
<dd>Cast by coerce()</dd> 
<dt>Error: cannot create a $type to add this to my collection.</dt> 
<dd>Some options are specified to create a $type object, which is native to this collection. However, for some reason this failed. Cast by addRole()</dd> 
<dt>Error: cannot load collection module for $type ($class): $@</dt> 
<dd>Either the specified $type does not exist, or that module named $class returns compilation errors. If the type as specified in the warning is not the name of a package, you specified a nickname which was not defined. Maybe you forgot the 'require' the package which defines the nickname. Cast by addCollection()</dd> 
<dt>Error: cannot rename $from into $to: already exists.</dt> 
<dd>Cast by renameRole()</dd> 
<dt>Error: cannot rename $from into $to: doesn't exist.</dt> 
<dd>Cast by renameRole()</dd> 
<dt>Error: invalid collection $name.</dt> 
<dd>The collection with $name does not exist and can not be created. Cast by add()</dd> 
<dt>Error: this $object is not a collection.</dt> 
<dd>Cast by addCollection()</dd> 
<dt>Error: wrong type of role for $collection: requires a $expect but got a $type.</dt> 
<dd>Each $collection groups sets of roles of one specific type ($expect). You cannot add objects of a different $type. Cast by addRole()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
