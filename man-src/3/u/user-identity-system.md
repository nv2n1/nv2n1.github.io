---
title: "User::Identity::System(3)"
name: "user-identity-system"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-identity-system/"
description: "User::Identity::System – physical system of a person"
---

<p>User::Identity::System – physical system of a person</p> <h2>INHERITANCE</h2>
<pre> User::Identity::System
   is a User::Identity::Item
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use User::Identity;
  use User::Identity::System;
  my $me   = User::Identity-&gt;new(...);
  my $server = User::Identity::System-&gt;new(...);
  $me-&gt;add(system =&gt; $server);
  # Simpler
  use User::Identity;
  my $me   = User::Identity-&gt;new(...);
  my $addr = $me-&gt;add(system =&gt; ...);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;User::Identity::System&quot; object contains the description of the user's presence on a system. The systems are collected by an User::Identity::Collection::Systems object.</p>
<p>Nearly all methods can return &quot;undef&quot;.</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Item.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Item.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Item.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>Create a new system. You can specify a name as first argument, or in the OPTION list. Without a specific name, the organization is used as name.  <pre> -Option     --Defined in          --Default
  description  User::Identity::Item  undef
  hostname                           'localhost'
  location                           undef
  name         User::Identity::Item  &lt;required&gt;
  os                                 undef
  parent       User::Identity::Item  undef
  password                           undef
  username                           undef
    </pre> </dd>
</dl> <dl> 
<dt>description =&gt; STRING</dt> 
 
<dt>hostname =&gt; $name</dt> 
<dd>The $name of the described system. It is preferred to use full system names, not abbreviations. For instance, you can better use &quot;www.tux.aq&quot; than &quot;www&quot; to avoid confusion.</dd> 
<dt>location =&gt; $nick|OBJECT</dt> 
<dd>The $nick of a location which is defined for the same user. You can also specify a User::Identity::Location OBJECT.</dd> 
<dt>name =&gt; STRING</dt> 
 
<dt>os =&gt; STRING</dt> 
<dd>The name of the operating system which is run on the server. It is advised to use the names as used by Perl's $^O variable. See the perlvar man-page for this variable, and perlport for the possible values.</dd> 
<dt>parent =&gt; OBJECT</dt> 
 
<dt>password =&gt; STRING</dt> 
<dd>The password to be used to login. This password must be un-encoded: directly usable. Be warned that storing un-encoded passwords is a high security list.</dd> 
<dt>username =&gt; STRING</dt> 
<dd>The username to be used to login to this host.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>hostname</b>()</dt> 
 
<dt>$obj-&gt;<b>location</b>()</dt> 
<dd>Returns the object which describes to which location this system relates. The location may be used to find the name of the organization involved, or to create a signature. If no location is specified, &quot;undef&quot; is returned.</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>os</b>()</dt> 
 
<dt>$obj-&gt;<b>password</b>()</dt> 
 
<dt>$obj-&gt;<b>username</b>()</dt> 

</dl> <h3>Collections</h3>
<p>Extends &quot;Collections&quot; in User::Identity::Item.</p>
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
<p>Extends &quot;Searching&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>find</b>($collection, $role)</dt> 
<dd>Inherited, see &quot;Searching&quot; in User::Identity::Item</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot load collection module for $type ($class): $@</dt> 
<dd>Either the specified $type does not exist, or that module named $class returns compilation errors. If the type as specified in the warning is not the name of a package, you specified a nickname which was not defined. Maybe you forgot the 'require' the package which defines the nickname. Cast by addCollection()</dd> 
<dt>Error: nvalid collection $name.</dt> 
<dd>The collection with $name does not exist and can not be created. Cast by add()</dd> 
<dt>Error: this $object is not a collection.</dt> 
<dd>Cast by addCollection()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of User-Identity version 4.00, built on December 12, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2003-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
