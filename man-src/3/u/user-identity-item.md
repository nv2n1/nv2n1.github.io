---
title: "User::Identity::Item(3)"
name: "user-identity-item"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-identity-item/"
description: "User::Identity::Item – general base class for User::Identity"
---

<p>User::Identity::Item – general base class for User::Identity</p> <h2>INHERITANCE</h2>
<pre> User::Identity::Item is extended by
   Mail::Identity
   User::Identity
   User::Identity::Archive
   User::Identity::Collection
   User::Identity::Location
   User::Identity::System
</pre>  <h2>DESCRIPTION</h2>
<p>This &quot;User::Identity::Item&quot; base class is extended into useful modules: it has no use by its own.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>   <pre> -Option     --Default
  description  undef
  name         &lt;required&gt;
  parent       undef
    </pre> </dd>
</dl> <dl> 
<dt>description =&gt; STRING</dt> 
<dd>Free format description on the collected item.</dd> 
<dt>name =&gt; STRING</dt> 
<dd>A simple name for this item. Try to give a useful name in the context of the item time. Each time when you lookup items, you need to specify this name, so it should be unique and not to hard to handle in your program. For instance, when a person is addressed, you usually will give him/her this a nickname.</dd> 
<dt>parent =&gt; OBJECT</dt> 
<dd>The encapsulating object: the object which collects this one.</dd>
</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Free format description on this item. Please do not add any significance to the content of this field: if you are in need for an extra attribute, please contact the author of the module to implement it, or extend the object to suit your needs.</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>The new name of this item. Names are unique within a collection... a second object with the same name within any collection will destroy the already existing object with that name. <p>Changing the name of an item is quite dangerous. You probably want to call <b>User::Identity::Collection::renameRole()</b> instead.</p> </dd>
</dl> <h3>Collections</h3>
<dl> 
<dt>$obj-&gt;<b>add</b>($collection, $role)</dt> 
<dd>The $role is added to the $collection. The $collection is the name of a collection, which will be created automatically with <b>addCollection()</b> if needed. The $collection can also be specified as existing collection object. <p>The $role is anything what is acceptable to <b>User::Identity::Collection::addRole()</b> of the collection at hand, and is returned. $role typically is a list of parameters for one role, or a reference to an array containing these values.</p> <p>» example:</p>  <pre>  my $ui   = User::Identity-&gt;new(...);
  my $home = $ui-&gt;add(location =&gt; [home =&gt; street =&gt; '27 Roadstreet', ...] );
  my $work = $ui-&gt;add(location =&gt; work, tel =&gt; '+31-2231-342-13', ... );
  my $travel = User::Identity::Location-&gt;new(travel =&gt; ...);
  $ui-&gt;add(location =&gt; $travel);
  my $system = User::Identity::Collection::System-&gt;new(...);
  $ui-&gt;add($system =&gt; 'localhost');
    </pre> </dd> 
<dt>$obj-&gt;<b>addCollection</b>( $object | &lt;[$type], %options&gt; )</dt> 
<dd>Add a new collection of roles to an item. This can be achieved in two ways: either create an User::Identity::Collection $object yourself and then pass that to this method, or supply all the %options needed to create such an object and it will be created for you. The object which is added is returned, and can be used for many methods directly. <p>For %options, see the specific type of collection. Additional options are listed below.</p>  <pre> -Option--Default
  type    &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>type =&gt; STRING|$class</dt> 
<dd>The nickname of a collection class or the $class name itself of the object to be created. Required if an object has to be created. Predefined type nicknames are &quot;email&quot;, &quot;system&quot;, and &quot;location&quot;.</dd>
</dl> <p>» example:</p>

<pre>  my $me   = User::Identity-&gt;new(...);
  my $locs = User::Identity::Collection::Locations-&gt;new();
  $me-&gt;addCollection($locs);
  my $email = $me-&gt;addCollection(type =&gt; 'email');
  my $email = $me-&gt;addCollection('email');
</pre> <dl> 
<dt>$obj-&gt;<b>collection</b>($name)</dt> 
<dd>In scalar context the collection object with the $name is returned. In list context, all the roles within the collection are returned. <p>» example:</p>  <pre>  my @roles = $me-&gt;collection('email');        # list of collected items
  my @roles = $me-&gt;collection('email')-&gt;roles; # same of collected items
  my $coll  = $me-&gt;collection('email');        # a User::Identity::Collection
    </pre> </dd> 
<dt>$obj-&gt;<b>parent</b>( [$parent] )</dt> 
<dd>Returns the parent of an Item (the enclosing item). This may return &quot;undef&quot; if the object is stand-alone.</dd> 
<dt>$obj-&gt;<b>removeCollection</b>($object|$name)</dt> 
 
<dt>$any-&gt;<b>type</b>()</dt> 
<dd>Returns a nice symbolic name for the type.</dd> 
<dt>$obj-&gt;<b>user</b>()</dt> 
<dd>Go from this object to its parent, to its parent, and so on, until a User::Identity is found or the top of the object tree has been reached. <p>» example:</p>  <pre>  print $email-&gt;user-&gt;fullName;
    </pre> </dd>
</dl> <h3>Searching</h3>
<dl> 
<dt>$obj-&gt;<b>find</b>($collection, $role)</dt> 
<dd>Returns the object with the specified $role within the named collection. The collection can be specified as name or object. <p>» example:</p>  <pre>  my $role  = $me-&gt;find(location =&gt; 'work');       # one location
  my $role  = $me-&gt;collection('location')-&gt;find('work'); # same
  my $email = $me-&gt;addCollection('email');
  $me-&gt;find($email =&gt; 'work');
  $email-&gt;find('work');   # same
    </pre> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: Unknown option $name for a $class</dt> 
<dd>One used option is not defined. Check the manual page of the class to see which options are accepted. Cast by new()</dd> 
<dt>Error: cannot load collection module for $type ($class): $@</dt> 
<dd>Either the specified $type does not exist, or that module named $class returns compilation errors. If the type as specified in the warning is not the name of a package, you specified a nickname which was not defined. Maybe you forgot the 'require' the package which defines the nickname. Cast by addCollection()</dd> 
<dt>Error: each item requires a name.</dt> 
<dd>You have to specify a name for each item. These names need to be unique within one collection, but feel free to give the same name to an e-mail address and a location. Cast by new()</dd> 
<dt>Error: nvalid collection $name.</dt> 
<dd>The collection with $name does not exist and can not be created. Cast by add()</dd> 
<dt>Error: this $object is not a collection.</dt> 
<dd>Cast by addCollection()</dd> 
<dt>Warning: unknown option '$name' for $class.</dt> 
<dd>One or more parameters are unknown options. Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of User-Identity version 4.00, built on December 12, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2003-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
