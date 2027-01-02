---
title: "User::Identity::Archive(3)"
name: "user-identity-archive"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-identity-archive/"
description: "User::Identity::Archive – base class for archiving user information"
---

<p>User::Identity::Archive – base class for archiving user information</p> <h2>INHERITANCE</h2>
<pre> User::Identity::Archive
   is a User::Identity::Item
 User::Identity::Archive is extended by
   User::Identity::Archive::Plain
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use User::Identity::Archive::Plain;
  my $friends = User::Identity::Archive::Plain-&gt;new('friends');
  $friends-&gt;from(\*FH);
  $friends-&gt;from('.friends');</code></pre><h2>DESCRIPTION</h2>
<p>An archive stores collections. It depends on the type of archive how and where that is done. Some archivers may limit the kinds of selections which can be stored.</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Item.</p>  <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Item.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Item.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>   <pre> -Option     --Defined in          --Default
  description  User::Identity::Item  undef
  from                               undef
  name         User::Identity::Item  &lt;required&gt;
  parent       User::Identity::Item  undef
    </pre> </dd>
</dl> <dl> 
<dt>description =&gt; STRING</dt> 
 
<dt>from =&gt; $filehandle|$file</dt> 
 
<dt>name =&gt; STRING</dt> 
 
<dt>parent =&gt; OBJECT</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd>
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
</dl> <h3>Access to the archive</h3>
<dl> 
<dt>$obj-&gt;<b>from</b>($source, %options)</dt> 
<dd>Read definitions from the specified $source, which usually can be a filehandle or filename. The syntax used in the information $source is archiver dependent. <p>Not all archivers implement from(), so you may want to check with UNIVERSAL::can() beforehand.</p> <p>» example:</p>  <pre>  use User::Identity::Archive::Some;
  my $a = User::Identity::Archive::Some-&gt;new('xyz');
  $a-&gt;from(\*STDIN) if $a-&gt;can('from');
    </pre> </dd>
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
