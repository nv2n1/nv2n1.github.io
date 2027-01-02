---
title: "Mail::Box::Locker(3)"
name: "mail-box-locker"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-locker/"
description: "Mail::Box::Locker – manage the locking of mail folders"
---

<p>Mail::Box::Locker – manage the locking of mail folders</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Locker
   is a Mail::Reporter
 Mail::Box::Locker is extended by
   Mail::Box::Locker::DotLock
   Mail::Box::Locker::FcntlLock
   Mail::Box::Locker::Flock
   Mail::Box::Locker::Multi
   Mail::Box::Locker::Mutt
   Mail::Box::Locker::NFS
   Mail::Box::Locker::POSIX
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Box::Locker;
  my $locker = new Mail::Box::Locker(folder =&gt; $folder);
  $locker-&gt;lock;
  $locker-&gt;isLocked;
  $locker-&gt;hasLock;
  $locker-&gt;unlock;
  use Mail::Box;
  my $folder = Mail::Box-&gt;new(lock_method =&gt; 'DOTLOCK');
  print $folder-&gt;locker-&gt;type;</code></pre><h2>DESCRIPTION</h2>
<p>Each Mail::Box will create its own &quot;Mail::Box::Locker&quot; object which will handle the locking for it. You can access of the object directly from the folder, as shown in the examples below.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new lock. You may do this directly. However, in most cases the lock will not be separately instantiated but will be the second class in a multiple inheritance construction with a Mail::Box. <p>Generally the client program specifies the locking behavior through options given to the folder class. Improves base, see &quot;Constructors&quot; in Mail::Reporter</p>  <pre> -Option --Default
  expires  1 hour
  file     undef
  folder   &lt;C&lt;undef&gt;&gt;
  method   'DOTLOCK'
  timeout  10
    </pre> </dd>
</dl> <dl> 
<dt>expires =&gt; $seconds</dt> 
<dd>How long can a lock exist? If a different e-mail program leaves a stale lock, then this lock will be removed automatically after the specified number of seconds.</dd> 
<dt>file =&gt; $file</dt> 
<dd>Name of the $file to lock. By default, the name of the folder is taken.</dd> 
<dt>folder =&gt; $folder</dt> 
<dd>Which $folder is to be locked, a Mail::Box object.</dd> 
<dt>method =&gt; $name|CLASS|\@names</dt> 
<dd>Which kind of locking, specified as one of the following tokens as $name. You may also specify a CLASS name, or multiple @names. In the latter case, a 'multi' locker is started with all the specified @names. <p>Supported locking method names are (lower-case is also accepted)</p> </dd>
</dl> <dl> 
<dt>'DOTLOCK'</dt> 
<dd>The folder handler creates a file which signals that it is in use. This is a bit problematic, because not all mail-handling software agree on the name of the file to be created. <p>On various folder types, the lockfile differs. See the documentation for each folder, which describes the locking strategy as well as special options to change the default behavior.</p> </dd> 
<dt>'FLOCK'</dt> 
<dd>For some folder handlers, locking is based on a file locking mechanism provided by the operating system. However, this does not work on all systems, such as network filesystems, and such. This also doesn't work on folders based on directories (Mail::Box::Dir and derived).</dd> 
<dt>'FCNTLLOCK'</dt> 
<dd>POSIX locking via File::FcntlLock, which works on more platforms. However, that module requires a C compiler to install.</dd> 
<dt>'POSIX'</dt> 
<dd>Use the POSIX standard fcntl locking.</dd> 
<dt>'MULTI'</dt> 
<dd>Use ALL available locking methods at the same time, to have a bigger chance that the folder will not be modified by some other application which uses an unspecified locking method. When one of the locking methods disallows access, the locking fails.</dd> 
<dt>'MUTT'</dt> 
<dd>Use the external program 'mutt_dotlock' to lock and unlock.</dd> 
<dt>'NFS'</dt> 
<dd>A kind of &quot;dotlock&quot; file-locking mechanism, but adapted to work over NFS. Extra precaution is needed because an &quot;open O_EXCL&quot; on NFS is not an atomic action.</dd> 
<dt>'NONE'</dt> 
<dd>Do not use locking.</dd>
</dl> <p>The other option is to produce your own &quot;Mail::Box::Locker&quot; derived class, which implements the desired locking method. (Please consider offering it for inclusion in the public Mail::Box module!) Create an instance of that class with this parameter:</p>

<pre>  my $locker = Mail::Box::Locker::MyOwn-&gt;new;
  $folder-&gt;open(locker =&gt; $locker);
</pre> <dl> 
<dt>timeout =&gt; $seconds|'NOTIMEOUT'</dt> 
<dd>How long to wait while trying to acquire the lock. The lock request will fail when the specified number of $seconds is reached. If 'NOTIMEOUT' is specified, the module will wait until the lock can be taken. <p>Whether it is possible to limit the wait time is platform- and locking-method-specific. For instance, the `dotlock' method on Windows will always wait until the lock has been received.</p> </dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>expires</b>( [SECONDS] )</dt> 
<dd>Get/Set the expiration time. Not available for all lockers.</dd> 
<dt>$obj-&gt;<b>filename</b>( [$filename] )</dt> 
<dd>Returns the filename which is used to lock the folder, optionally after setting it to the specified $filename. <p>» example:</p>  <pre>  print $locker-&gt;filename;
    </pre> </dd> 
<dt>$obj-&gt;<b>folder</b>( [$folder] )</dt> 
<dd>Returns the folder object which is locker.</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Returns the method used to lock the folder. See the new(method) for details on how to specify the lock method. The name of the method is returned in upper-case. <p>» example:</p>  <pre>  if($locker-&gt;name eq 'FLOCK') ...
    </pre> </dd> 
<dt>$obj-&gt;<b>timeout</b>( [SECONDS] )</dt> 
<dd>Get/Set the timeout. Not available for all lockers.</dd>
</dl> <h3>Locking</h3>
<dl> 
<dt>$obj-&gt;<b>hasLock</b>()</dt> 
<dd>Check whether the folder has the lock. <p>» example:</p>  <pre>  if($locker-&gt;hasLock) {...}
  if($folder-&gt;locker-&gt;hasLock) {...}
    </pre> </dd> 
<dt>$obj-&gt;<b>isLocked</b>()</dt> 
<dd>Test if the folder is locked by this or a different application. <p>» example:</p>  <pre>  if($locker-&gt;isLocked) {...}
  if($folder-&gt;locker-&gt;isLocked) {...}
    </pre> </dd> 
<dt>$obj-&gt;<b>lock</b>($folder)</dt> 
<dd>Get a lock on a folder. This will return &quot;false&quot; if the lock fails. <p>» example:</p>  <pre>  $locker-&gt;lock or die;
  if($folder-&gt;locker-&gt;lock) {...}
    </pre> </dd> 
<dt>$obj-&gt;<b>unlock</b>()</dt> 
<dd>Undo the lock on a folder. <p>» example:</p>  <pre>  $locker-&gt;unlock;
  $folder-&gt;locker-&gt;unlock;
    </pre> </dd>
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
<dd>When the locker is destroyed, for instance when the folder is closed or the program ends, the lock will be automatically removed. Improves base, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: failed to use locking module $class: $@</dt> 
<dd>Cast by new()</dd> 
<dt>Error: no locking method $name defined: use @avail</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box version 4.02, built on April 10, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
