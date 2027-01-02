---
title: "User::Identity::Location(3)"
name: "user-identity-location"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-identity-location/"
description: "User::Identity::Location – physical location of a person"
---

<p>User::Identity::Location – physical location of a person</p> <h2>INHERITANCE</h2>
<pre> User::Identity::Location
   is a User::Identity::Item
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use User::Identity;
  use User::Identity::Location;
  my $me   = User::Identity-&gt;new(...);
  my $addr = User::Identity::Location-&gt;new(...);
  $me-&gt;add(location =&gt; $addr);
  # Simpler
  use User::Identity;
  my $me   = User::Identity-&gt;new(...);
  my $addr = $me-&gt;add(location =&gt; ...);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;User::Identity::Location&quot; object contains the description of a physical location of a person: home, work, travel. The locations are collected by a User::Identity::Collection::Locations object.</p>
<p>Nearly all methods can return &quot;undef&quot;. Some methods produce language or country specific output.</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Item.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Item.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Item.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>Create a new location. You can specify a name as first argument, or in the OPTION list. Without a specific name, the organization is used as name.  <pre> -Option      --Defined in          --Default
  country                             undef
  country_code                        undef
  description   User::Identity::Item  undef
  fax                                 undef
  name          User::Identity::Item  &lt;required&gt;
  organization                        undef
  parent        User::Identity::Item  undef
  pc                                  undef
  phone                               undef
  pobox                               undef
  pobox_pc                            undef
  postal_code                         &lt;value of option pc&gt;
  state                               undef
  street                              undef
    </pre> </dd>
</dl> <dl> 
<dt>country =&gt; STRING</dt> 
 
<dt>country_code =&gt; STRING</dt> 
 
<dt>description =&gt; STRING</dt> 
 
<dt>fax =&gt; STRING|ARRAY</dt> 
 
<dt>name =&gt; STRING</dt> 
 
<dt>organization =&gt; STRING</dt> 
 
<dt>parent =&gt; OBJECT</dt> 
 
<dt>pc =&gt; STRING</dt> 
<dd>Short name for &quot;postal_code&quot;.</dd> 
<dt>phone =&gt; STRING|ARRAY</dt> 
 
<dt>pobox =&gt; STRING</dt> 
 
<dt>pobox_pc =&gt; STRING</dt> 
 
<dt>postal_code =&gt; STRING</dt> 
 
<dt>state =&gt; STRING</dt> 
 
<dt>street =&gt; STRING</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>city</b>()</dt> 
<dd>The city where the address is located.</dd> 
<dt>$obj-&gt;<b>country</b>()</dt> 
<dd>The country where the address is located. If the name of the country is not known but a country code is defined, the name will be looked-up using Geography::Countries (if installed).</dd> 
<dt>$obj-&gt;<b>countryCode</b>()</dt> 
<dd>Each country has an ISO standard abbreviation. Specify the country or the country code, and the other will be filled in automatically.</dd> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>fax</b>()</dt> 
<dd>One or more fax numbers, like <b>phone()</b>.</dd> 
<dt>$obj-&gt;<b>fullAddress</b>()</dt> 
<dd>Create an address to put on a postal mailing, in the format as normal in the country where it must go to. To be able to achieve that, the country code must be known. If the city is not specified or no street or pobox is given, &quot;undef&quot; will be returned: an incomplete address. <p>» example:</p>  <pre>  print $uil-&gt;fullAddress;
  print $user-&gt;find(location =&gt; 'home')-&gt;fullAddress;
    </pre> </dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>organization</b>()</dt> 
<dd>The organization (for instance company) which is related to this location.</dd> 
<dt>$obj-&gt;<b>phone</b>()</dt> 
<dd>One or more phone numbers. Please use the international notation, which starts with '+', for instance &quot;+31-26-12131&quot;. In scalar context, only the first number is produced. In list context, all numbers are presented.</dd> 
<dt>$obj-&gt;<b>pobox</b>()</dt> 
<dd>Post Office mail box specification. Use &quot;P.O.Box 314&quot;, not simple 314.</dd> 
<dt>$obj-&gt;<b>poboxPostalCode</b>()</dt> 
<dd>The postal code related to the Post-Office mail box. Defined by <b>new()</b> option &quot;pobox_pc&quot;.</dd> 
<dt>$obj-&gt;<b>postalCode</b>()</dt> 
<dd>The postal code is very country dependent. Also, the location of the code within the formatted string is country dependent.</dd> 
<dt>$obj-&gt;<b>state</b>()</dt> 
<dd>The state, which is important for some countries but certainly not for the smaller ones. Only set this value when you state has to appear on printed addresses.</dd> 
<dt>$obj-&gt;<b>street</b>()</dt> 
<dd>Returns the address of this location. Since Perl 5.7.3, you can use unicode in strings, so why not format the address nicely?</dd>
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
