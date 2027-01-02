---
title: "Mail::Box::Locker::Multi(3)"
name: "mail-box-locker-multi"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-locker-multi/"
description: "Mail::Box::Locker::Multi – lock a folder in all ways which work"
---

<p>Mail::Box::Locker::Multi – lock a folder in all ways which work</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Locker::Multi
   is a Mail::Box::Locker
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  See Mail::Box::Locker</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;::Multi&quot; locker locks a folder in each way it can. This way, the chance is highest that any other program will leave the folder alone during our access to it.</p>
<p>NFS-lock and Flock are tried. More may be added when the ways to lock are extended. DotLock overlaps with NFS-lock, but NFS-lock is safer, so that version is preferred.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Locker.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Locker.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Locker.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>You may also pass all %options understood by the initiated lockers used by the multi locker. Improves base, see &quot;METHODS&quot; in Mail::Box::Locker  <pre> -Option --Defined in       --Default
  expires  Mail::Box::Locker  1 hour
  file     Mail::Box::Locker  undef
  folder   Mail::Box::Locker  &lt;C&lt;undef&gt;&gt;
  method   Mail::Box::Locker  'MULTI'
  timeout  Mail::Box::Locker  10
  use                         &lt;all possible&gt;
    </pre> </dd>
</dl> <dl> 
<dt>expires =&gt; $seconds</dt> 
 
<dt>file =&gt; $file</dt> 
 
<dt>folder =&gt; $folder</dt> 
 
<dt>method =&gt; $name|CLASS|\@names</dt> 
 
<dt>timeout =&gt; $seconds|'NOTIMEOUT'</dt> 
 
<dt>use =&gt; ARRAY-of-(NAMES|LOCKER)</dt> 
<dd>Array of locker type NAMES or LOCKER objects to be used to lock one folder. The type NAMES are converted into objects. When you create your own LOCKER objects, be sure to set the timeout very short (preferably to 1). <p>Some locking types are not available on some platforms, so they will not be excluded from the default list (NFS POSIX Flock).</p> </dd>
</dl> <p>» example: using a subset of multi-lockers</p>

<pre>  my $locker = Mail::Box::Locker::Multi-&gt;new(use =&gt; ['DOTLOCK','FLOCK']);
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Locker.</p>
<dl> 
<dt>$obj-&gt;<b>expires</b>( [SECONDS] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>filename</b>( [$filename] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>folder</b>( [$folder] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Locker</dd> 
<dt>$obj-&gt;<b>lockers</b>()</dt> 
<dd>Returns a list with all locker objects used by this object.</dd> 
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
<dt>$obj-&gt;<b>lock</b>($folder)</dt> 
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
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
