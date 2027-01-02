---
title: "Mail::Message::Field::Address(3)"
name: "mail-message-field-address"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field-address/"
description: "Mail::Message::Field::Address – One e-mail address"
---

<p>Mail::Message::Field::Address – One e-mail address</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field::Address
   is a Mail::Identity
   is a User::Identity::Item
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $addr = Mail::Message::Field::Address-&gt;new(...);
  my $ui   = User::Identity-&gt;new(...);
  my $addr = Mail::Message::Field::Address-&gt;coerce($ui);
  my $mi   = Mail::Identity-&gt;new(...);
  my $addr = Mail::Message::Field::Address-&gt;coerce($mi);
  print $addr-&gt;address;
  print $addr-&gt;fullName;   # possibly unicode!
  print $addr-&gt;domain;</code></pre><h2>DESCRIPTION</h2>
<p>Many header fields can contain e-mail addresses. Each e-mail address can be represented by an object of this class. These objects will handle interpretation and character set encoding and decoding for you.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Identity.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>When the object is used in string context, it will return the encoded representation of the e-mail address, just like <b>string()</b> does.</dd> 
<dt>overload: <b>'bool'</b> use as boolean</dt> 
<dd>The object used as boolean will always return &quot;true&quot;</dd> 
<dt>overload: <b>'cmp'</b> string comparison</dt> 
<dd>Two address objects are the same when their email addresses are the same.</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Identity.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Identity.</p>
<dl> 
<dt>$obj-&gt;<b>coerce</b>( &lt;STRING|$object&gt;, %options )</dt> 
<dd>Try to coerce the $object into a &quot;Mail::Message::Field::Address&quot;. In case of a &quot;STRING&quot;, it is interpreted as an email address. <p>The %options are passed to the object creation, and overrule the values found in the $object. The result may be &quot;undef&quot; or a newly created object. If the $object is already of the correct type, it is returned unmodified.</p> <p>The $object may currently be a Mail::Address, a Mail::Identity, or a User::Identity. In case of the latter, one of the user's addresses is chosen at random.</p> </dd> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>parse</b>(STRING)</dt> 
<dd>Parse the string for an address. You never know whether one or more addresses are specified on a line (often applications are wrong), therefore, the &quot;STRING&quot; is first parsed for as many addresses as possible and then the one is taken at random.</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Identity.</p>
<dl> 
<dt>$obj-&gt;<b>address</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>comment</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>domain</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>language</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>location</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>organization</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>phrase</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd> 
<dt>$obj-&gt;<b>username</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Identity</dd>
</dl> <h3>Collections</h3>
<p>Extends &quot;Collections&quot; in Mail::Identity.</p>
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
</dl> <h3>Searching</h3>
<p>Extends &quot;Searching&quot; in Mail::Identity.</p>
<dl> 
<dt>$obj-&gt;<b>find</b>($collection, $role)</dt> 
<dd>Inherited, see &quot;Searching&quot; in User::Identity::Item</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>encoding</b>()</dt> 
<dd>Character-set encoding, like 'q' and 'b', to be used when non-ascii characters are to be transmitted.</dd>
</dl> <h3>Access to the content</h3>
<dl> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Returns an RFC compliant e-mail address, which will have character set encoding if needed. The objects are also overloaded to call this method in string context. <p>» example:</p>  <pre>  print $address-&gt;string;
  print $address;          # via overloading
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot coerce a $type into a $class</dt> 
<dd>When addresses are specified to be included in header fields, they may be coerced into Mail::Message::Field::Address objects first. What you specify is not accepted as address specification. This may be an internal error. Cast by coerce()</dd> 
<dt>Error: cannot load collection module for $type ($class): $@</dt> 
<dd>Either the specified $type does not exist, or that module named $class returns compilation errors. If the type as specified in the warning is not the name of a package, you specified a nickname which was not defined. Maybe you forgot the 'require' the package which defines the nickname. Cast by addCollection()</dd> 
<dt>Error: invalid collection $name.</dt> 
<dd>The collection with $name does not exist and can not be created. Cast by add()</dd> 
<dt>Error: this $object is not a collection.</dt> 
<dd>Cast by addCollection()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
