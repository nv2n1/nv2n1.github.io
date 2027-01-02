---
title: "User::Identity::Collection(3)"
name: "user-identity-collection"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-identity-collection/"
description: "User::Identity::Collection – base class for collecting roles of a user"
---

<p>User::Identity::Collection – base class for collecting roles of a user</p> <h2>INHERITANCE</h2>
<pre> User::Identity::Collection
   is a User::Identity::Item
 User::Identity::Collection is extended by
   User::Identity::Collection::Emails
   User::Identity::Collection::Locations
   User::Identity::Collection::Systems
   User::Identity::Collection::Users
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use User::Identity;
  use User::Identity::Collection;
  my $me    = User::Identity-&gt;new(...);
  my $set   = User::Identity::Collection::Emails-&gt;new(...);
  $me-&gt;addCollection($set);
  # Simpler
  use User::Identity;
  my $me    = User::Identity-&gt;new(...);
  my $set   = $me-&gt;addCollection(type =&gt; 'email', ...)
  my $set   = $me-&gt;addCollection('email', ...)
  my @roles = $me-&gt;collection('email');  # list of collected items
  my $coll  = $me-&gt;collection('email');  # a User::Identity::Collection
  my @roles = $coll-&gt;roles;
  my @roles = @$coll;                    # same, by overloading
  my $role  = $me-&gt;collection('email')-&gt;find($coderef);
  my $role  = $me-&gt;collection('location')-&gt;find('work');
  my $role  = $me-&gt;find(location =&gt; 'work');</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;User::Identity::Collection&quot; object maintains a set user related objects. It helps selecting these objects, which is partially common to all collections (for instance, each object has a name so you can search on names), and sometimes specific to the extension of this collection.</p>
<p>Currently imlemented extensions are</p>
<ul> <li><i>people</i> is a collection of users</li> <li><i>whereabouts</i> are locations</li> <li>a <i>mailinglist</i> is a <p>collection of email addresses</p> </li> <li>a <i>network</i> contains <p>groups of systems</p> </li>
</ul>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Item.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>Returns the name of the collection and a sorted list of defined items. <p>» example:</p>  <pre>  print &quot;$collection\n&quot;;  #   location: home, work
    </pre> </dd> 
<dt>overload: <b>@{}</b> array dereference</dt> 
<dd>When the reference to a collection object is used as array-reference, it will be shown as list of roles. <p>» example:</p>  <pre>  my $locations = $ui-&gt;collection('location');
  foreach my $loc (@$location) ...
  print $location-&gt;[0];
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Item.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Item.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>   <pre> -Option     --Defined in          --Default
  description  User::Identity::Item  undef
  item_type                          &lt;required&gt;
  name         User::Identity::Item  &lt;required&gt;
  parent       User::Identity::Item  undef
  roles                              undef
    </pre> </dd>
</dl> <dl> 
<dt>description =&gt; STRING</dt> 
 
<dt>item_type =&gt; CLASS</dt> 
<dd>The CLASS which is used to store the information for each of the maintained objects within this collection.</dd> 
<dt>name =&gt; STRING</dt> 
 
<dt>parent =&gt; OBJECT</dt> 
 
<dt>roles =&gt; $role|\@roles</dt> 
<dd>Immediately add some @roles to this collection. In case of an ARRAY, each element is passed separately to <b>addRole()</b>. So, you may end-up with an ARRAY of ARRAYS each grouping a set of options to create a role.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>itemType</b>()</dt> 
<dd>Returns the type of the items collected.</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>roles</b>()</dt> 
<dd>Returns all defined roles within this collection. Be warned: the rules are returned in random (hash) order.</dd>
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
</dl> <h3>Maintaining roles</h3>
<dl> 
<dt>$obj-&gt;<b>addRole</b>($role|([$name], %options))</dt> 
<dd>Adds a new role to this collection. $role is an object of the right type (depends on the extension of this module which type that is) or a list of %options which are used to create such role. The options can also be passed as reference to an ARRAY. The added role is returned. <p>» example:</p>  <pre>  my $uicl = User::Identity::Collection::Locations-&gt;new;
  my $uil  = User::Identity::Location-&gt;new(home =&gt; ...);
  $uicl-&gt;addRole($uil);
  $uicl-&gt;addRole(  home =&gt; address =&gt; 'street 32' );
  $uicl-&gt;addRole( [home =&gt; address =&gt; 'street 32'] );
    </pre> <p>Easier</p>  <pre>  $ui      = User::Identity;
  $ui-&gt;add(location =&gt; 'home', address =&gt; 'street 32' );
  $ui-&gt;add(location =&gt; [ 'home', address =&gt; 'street 32' ] );
    </pre> </dd> 
<dt>$obj-&gt;<b>removeRole</b>($role|$name)</dt> 
<dd>The deleted role is returned (if it existed).</dd> 
<dt>$obj-&gt;<b>renameRole</b>( &lt;$role|$oldname&gt;, $newname )</dt> 
<dd>Give the role a different name, and move it in the collection.</dd> 
<dt>$obj-&gt;<b>sorted</b>()</dt> 
<dd>Returns the roles sorted by name, alphabetically and case-sensitive.</dd>
</dl> <h3>Searching</h3>
<p>Extends &quot;Searching&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>find</b>($name|CODE|undef)</dt> 
<dd>Find the object with the specified $name in this collection. With &quot;undef&quot;, a randomly selected role is returned. <p>When a code reference is specified, all collected roles are scanned one after the other (in unknown order). For each role,</p>  <pre>  CODE-&gt;($object, $collection)
    </pre> <p>is called. When the &quot;CODE&quot; returns &quot;true&quot;, the role is selected. In list context, all selected roles are returned. In scalar context, the first match is returned and the scan is aborted immediately. Improves base, see &quot;Searching&quot; in User::Identity::Item</p> <p>» example:</p>  <pre>  my $emails = $ui-&gt;collection('emails');
  $emails-&gt;find('work');
  sub find_work($$) {
     my ($mail, $emails) = @_;
     $mail-&gt;location-&gt;name eq 'work';
  }
  my @at_work = $emails-&gt;find(\&amp;find_work);
  my @at_work = $ui-&gt;find(location =&gt; \&amp;find_work);
  my $any     = $ui-&gt;find(location =&gt; undef );
    </pre> </dd>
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
