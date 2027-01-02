---
title: "Mail::Box::Identity(3)"
name: "mail-box-identity"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-identity/"
description: "Mail::Box::Identity – represents an unopened folder"
---

<p>Mail::Box::Identity – represents an unopened folder</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Identity
   is a User::Identity::Item
 Mail::Box::Identity
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use User::Identity;
  use Mail::Box::Identity;
  my $me   = User::Identity-&gt;new(...);
  my $mailbox = Mail::Box::Identity-&gt;new(...);
  $me-&gt;add(folders =&gt; $mailbox);
  # Simpler
  use User::Identity;
  my $me   = User::Identity-&gt;new(...);
  my $addr = $me-&gt;add(folders =&gt; ...);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Mail::Box::Identity&quot; object contains the description of a single mailbox. The mailboxes are collected by an Mail::Box::Collection object. This corresponds with IMAP's &quot;\NoSelect&quot;, for instance.</p>
<p>Nearly all methods can return &quot;undef&quot;.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Item.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p>
<p>Extends &quot;METHODS&quot; in User::Identity::Item.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<p>Extends &quot;Constructors&quot; in User::Identity::Item.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option     --Defined in          --Default
  deleted                            &lt;C&lt;false&gt;&gt;
  description  User::Identity::Item  undef
  folder_type                        from parent
  inferiors                          1
  location                           undef
  manager                            &lt;from parent&gt;
  marked                             undef
  name         User::Identity::Item  &lt;required&gt;
  only_subs                          &lt;foldertype and name dependent&gt;
  parent       User::Identity::Item  undef
  subf_type                          &lt;same as parent&gt;
    </pre> </dd>
</dl> <dl> 
<dt>deleted =&gt; BOOLEAN</dt> 
<dd>The folder is flagged for deletion. This not have any implications yet, because it may still get undeleted.</dd> 
<dt>description =&gt; STRING</dt> 
 
<dt>folder_type =&gt; CLASS</dt> 
 
<dt>inferiors =&gt; BOOLEAN</dt> 
<dd>Can this folder have children? If not, this is cleared.</dd> 
<dt>location =&gt; $directory|$file</dt> 
<dd>The location of this folder. Often, only the manager can figure-out where this folder really is.</dd> 
<dt>manager =&gt; $object</dt> 
<dd>Any Mail::Box::Manager or Mail::Box::Manage::User $object.</dd> 
<dt>marked =&gt; 0|1|undef</dt> 
<dd>Whether the folder is flagged for some reason, for instance because new messages have arrived.</dd> 
<dt>name =&gt; STRING</dt> 
 
<dt>only_subs =&gt; BOOLEAN</dt> 
<dd>Some folder types can have messages in their toplevel folder, other cannot. That determines the default. See <b>Mail::Box::topFolderWithMessages()</b></dd> 
<dt>parent =&gt; OBJECT</dt> 
 
<dt>subf_type =&gt; $class</dt> 
<dd>The type for a subfolder collection, must extend class Mail::Box::Collection.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<p>Extends &quot;Attributes&quot; in User::Identity::Item.</p>
<dl> 
<dt>$obj-&gt;<b>deleted</b>( [BOOLEAN] )</dt> 
 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>folderType</b>()</dt> 
<dd>Returns the type of this folder.</dd> 
<dt>$obj-&gt;<b>fullname</b>( [$delimeter] )</dt> 
<dd>Returns the name of the folder, from the toplevel until this one, with the $delimeter string between each level. $delimeter default to a forward slash (a &quot;/&quot;).</dd> 
<dt>$obj-&gt;<b>inferiors</b>( [BOOLEAN] )</dt> 
<dd>&quot;Inferiors&quot; are &quot;subfolders&quot;. When this flag is set, it is permitted to create subfolders.</dd> 
<dt>$obj-&gt;<b>location</b>( [$filename|$directory|undef] )</dt> 
<dd>Returns the directory or filename of the folder. If this is not pre-defined, it is computed based on the knowledge about the folder type. Be sure to set the location of the toplevel folder to the folderdir of the user to get this to work.</dd> 
<dt>$obj-&gt;<b>manager</b>()</dt> 
<dd>Returns the manager (usually a Mail::Box::Manage::User which owns the folders. May be undefined, by default from parent.</dd> 
<dt>$obj-&gt;<b>marked</b>( [BOOLEAN|undef] )</dt> 
<dd>When something special has happened with the folder, this flag can be set (or cleared). The &quot;undef&quot; status is an &quot;unknown&quot;. In the IMAP4 protocol, 0 will result in a &quot;\Unmarked&quot;, a 1 results in a &quot;\Marked&quot;, and &quot;undef&quot; in nothing.</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>onlySubfolders</b>( [BOOLEAN] )</dt> 
<dd>Than this folder be opened (without trying) or not? The default depends on the folder type, and whether this is the toplevel folder or not. See <b>Mail::Box::topFolderWithMessages()</b></dd> 
<dt>$obj-&gt;<b>topfolder</b>()</dt> 
<dd>Run up the tree to find the highest level folder.</dd>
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
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h3>Subfolders</h3>
<dl> 
<dt>$obj-&gt;<b>addSubfolder</b>(Mail::Box::Identity-object|$data)</dt> 
<dd>Add a new folder into the administration. With $data, a new object will be instantiated first. The identity is returned on success.</dd> 
<dt>$obj-&gt;<b>folder</b>( [..., $name] )</dt> 
<dd>Returns the subfolder's object with $name or &quot;undef&quot; if it does not exist. When multiple NAMEs are added, those super folders are traverst first. Without any $name, the current object is returned <p>» example: get some folder</p>  <pre>  my $a = $user-&gt;folders-&gt;folder('b', 'a');
  my $name  = &quot;a:b:c&quot;;
  my $delim = &quot;:&quot;;
  my $f = $user-&gt;folders-&gt;folder(split $delim, $name);
    </pre> </dd> 
<dt>$obj-&gt;<b>foreach</b>(CODE)</dt> 
<dd>For each of the subfolders found below this point call &quot;CODE&quot;. This current folder is called first. Be warned that you may find identities with the <b>deleted()</b> flag on.</dd> 
<dt>$obj-&gt;<b>open</b>(%options)</dt> 
<dd>Open the folder which is described by this identity. Returned is some Mail::Box. The options are passed to <b>Mail::Box::Manager::open()</b>.</dd> 
<dt>$obj-&gt;<b>remove</b>( [$name] )</dt> 
<dd>Remove the folder (plus subfolders) with the $name. Without $name, this &quot;Mail::Box::Identity&quot; itself is removed. <p>The removed structure is returned, which is &quot;undef&quot; if not found. This is only an administrative remove, you still need a <b>Mail::Box::Manager::delete()</b>.</p> </dd> 
<dt>$obj-&gt;<b>rename</b>( $folder, [$newsubname] )</dt> 
<dd>Move the folder to a different super-$folder, under a NEW SUBfolder NAME. <p>» example: renaming a folder</p>  <pre>  my $top = $user-&gt;topfolder;
  my $new = $top-&gt;folder('xyz') or die;
  my $f   = $top-&gt;folder('abc', 'def')-&gt;rename($new, '123');
  print $f-&gt;name;      # 123
  print $f-&gt;fullname;  # =/xyz/123
    </pre> </dd> 
<dt>$obj-&gt;<b>subfolderNames</b>()</dt> 
<dd>Convenience method: returns the names of the collected subfolders.</dd> 
<dt>$obj-&gt;<b>subfolders</b>()</dt> 
<dd>Returns the subfolders or &quot;undef&quot; if there are none. This information is lazy evaluated and cached. In LIST context, the folder objects are returned (Mail::Box::Identity objects), in SCALAR context the collection, the Mail::Box::Collection.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot load collection module for $type ($class): $@</dt> 
<dd>Either the specified $type does not exist, or that module named $class returns compilation errors. If the type as specified in the warning is not the name of a package, you specified a nickname which was not defined. Maybe you forgot the 'require' the package which defines the nickname. Cast by addCollection()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: invalid collection $name.</dt> 
<dd>The collection with $name does not exist and can not be created. Cast by add()</dd> 
<dt>Error: it is not permitted to add subfolders to $folder.</dt> 
<dd>The <b>inferiors()</b> flag prohibits the creation of subfolders to this folder. Cast by addSubfolder()</dd> 
<dt>Error: the toplevel folder cannot be removed this way</dt> 
<dd>The Mail::Box::Identity folder administration structure requires a top directory. That top is registered somewhere (for instance by a Mail::Box::Manage::User). If you need to remove the top, you have to look for a method of that object. Cast by remove()</dd> 
<dt>Error: this $object is not a collection.</dt> 
<dd>Cast by addCollection()</dd> 
<dt>Error: toplevel directory requires explicit folder type.</dt> 
<dd>Cast by folderType()</dd> 
<dt>Error: toplevel directory requires explicit location.</dt> 
<dd>Cast by location()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
