---
title: "Mail::Box::Locker::DotLock(3)"
name: "mail-box-locker-dotlock"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-locker-dotlock/"
description: "Mail::Box::Locker::DotLock – lock a folder with a separate file"
---

<p>Mail::Box::Locker::DotLock – lock a folder with a separate file</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Locker::DotLock
   is a Mail::Box::Locker
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  See Mail::Box::Locker</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;::DotLock&quot; object lock the folder by creating a file with the same name as the folder, extended by &quot;.lock&quot;.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Locker.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Locker.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Locker.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Name of the file to lock. By default, the folder's name is extended with &quot;.lock&quot;. Improves base, see &quot;METHODS&quot; in Mail::Box::Locker  <pre> -Option      --Defined in       --Default
  dotlock_file                     undef
  expires       Mail::Box::Locker  1 hour
  file          Mail::Box::Locker  &lt;folderfile&gt;.lock
  folder        Mail::Box::Locker  &lt;C&lt;undef&gt;&gt;
  method        Mail::Box::Locker  'DOTLOCK'
  timeout       Mail::Box::Locker  10
    </pre> </dd>
</dl> <dl> 
<dt>dotlock_file =&gt; $file</dt> 
<dd>Alternative name for &quot;file&quot;, especially useful to confusion when the multi locker is used.</dd> 
<dt>expires =&gt; $seconds</dt> 
 
<dt>file =&gt; $file</dt> 
 
<dt>folder =&gt; $folder</dt> 
 
<dt>method =&gt; $name|CLASS|\@names</dt> 
 
<dt>timeout =&gt; $seconds|'NOTIMEOUT'</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Locker.</p>
<dl> 
<dt>$obj-&gt;<b>expires</b>( [SECONDS] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>filename</b>( [$filename] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>folder</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>timeout</b>( [SECONDS] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Locker</dd>
</dl> <h3>Locking</h3>
<p>Extends &quot;Locking&quot; in Mail::Box::Locker.</p>
<dl> 
<dt>$obj-&gt;<b>hasLock</b>()</dt> 
<dd>Inherited, see &quot;Locking&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>isLocked</b>()</dt> 
<dd>Inherited, see &quot;Locking&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>lock</b>()</dt> 
<dd>Inherited, see &quot;Locking&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>unlock</b>()</dt> 
<dd>Inherited, see &quot;Locking&quot; in Mail::Box::Locker</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Locker.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::Locker.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Box::Locker</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Dotlock requires a lock file name.</dt> 
<dd>Cast by folder()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: couldn't remove lockfile $file: $!</dt> 
<dd>Cast by unlock()</dd> 
<dt>Fault: failed to remove expired lockfile $file: $!</dt> 
<dd>Cast by lock()</dd> 
<dt>Warning: folder already locked with file $file</dt> 
<dd>Cast by lock()</dd> 
<dt>Fault: lockfile $file can never be created: $!</dt> 
<dd>Cast by lock()</dd> 
<dt>Warning: removed expired lockfile $file</dt> 
<dd>Cast by lock()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
