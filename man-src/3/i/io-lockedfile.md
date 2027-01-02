---
title: "IO::LockedFile(3)"
name: "io-lockedfile"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-lockedfile/"
description: "IO::LockedFile – supply object methods for locking files"
---

<p>IO::LockedFile – supply object methods for locking files</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::LockedFile;
  # create new locked file object. $file will hold a file handle.
  # if the file is already locked, the method will not return until the
  # file is unlocked 
  my $file = new IO::LockedFile("&gt;locked1.txt");
  # when we close the file - it become unlocked.
  $file-&gt;close();
  # suppose we did not have the line above, we can also delete the
  # object, and the file is automatically unlocked and closed.
  $file = undef;</code></pre><h2>DESCRIPTION</h2>
<p>In its simplistic use, the <b>IO::LockedFile</b> class gives us the same interface of the <b>IO::File</b> class with the unique difference that the files we deal with are locked using the <b>Flock</b> mechanism (using the &quot;flock&quot; function).</p>
<p>If during the running of the process, it crashed - the file will be automatically unlocked. Actually - if the <b>IO::LockedFile</b> object goes out of scope, the file is automatically closed and unlocked.</p>
<p>So, if you are just interested in having locked files with &quot;flock&quot;, you can skip most of the documentation below.</p>
<p>If, on the other hand, you are interested in locking files with other schemes then <b>Flock</b>, or you want to control the behavior of the locking (having non blocking lock for example), read on.</p>
<p>Actually the class <b>IO::LockedFile</b> is kind of abstract class.</p>
<p>Why abstract? Because methods of this class call the methods &quot;lock&quot; and &quot;unlock&quot;. But those methods are not really implemented in this class. They suppose to be implemented in the derived classes of <b>IO::LockedFile</b>.</p>
<p>Why &quot;kind&quot; of abstract? Because the constructor of this class will return an object!</p>
<p>How abstract class can create objects? This is done by having the constructor returning object that is actually an object of one of the derived classes of <b>IO::LockedFile</b>.</p>
<p>So by default the constructor of <b>IO::LockedFile</b> will return an object of <b>IO::LockedFile::Flock</b>. For example, the following:</p>

<pre>   use IO::LockedFile;
   $lock = new IO::LockedFile(&quot;&gt;bla&quot;);
   print ref($lock);
</pre>
<p>Will give:</p>

<pre>   IO::LockedFile::Flock
</pre>
<p>So what are the conclusions here?</p>
<p>First of all - do not be surprised to get object of derived class from the constructor of <b>IO::LockedFile</b>.</p>
<p>Secondly - by changing the default behavior of the constructor of <b>IO::LockedFile</b>, we can get object of other class which means that we have a locked file that is locked with other scheme.</p>
<p>The default behavior of the constructor is determined by the global options.</p>
<p>We can access this global options, or the options per object using the method &quot;set_option&quot; and &quot;get_option&quot;.</p>
<p>We can set the global options in the use line:</p>

<pre>  use IO::LockedFile 'Flock'; # set the default scheme to be Flock
  use IO::LockedFile ( scheme =&gt; Flock );
</pre>
<p>We can also set the options of a new object by passing the options to the constructor, as we will see below. We can change the options of an existing object by using the &quot;set_option&quot; method.</p>
<p>Which options are available?</p>
<dl> 
<dt><i>scheme</i></dt> 
<dd>The <i>scheme</i> let us define which derived class we use for the object we create. See below which derived classes are available. The default scheme is 'Flock'.</dd> 
<dt><i>block</i></dt> 
<dd>The <i>block</i> option can be 1 or 0 (true or false). If it is 1, a call to the &quot;open&quot; method or to the constructor will be blocked if the file we try to open is already locked. This means that those methods will not return till the file is unlocked. If the value of the <i>block</i> option is 0, the &quot;open&quot; and the constructor will return immediately in any case. If the file is locked, those methods will return undef. The default value of the <i>block</i> option is 1.</dd> 
<dt><i>lock</i></dt> 
<dd>The <i>lock</i> option can be 1 or 0 (true or false). It defines if the file we open when we create the object will be opened locked. Sometimes, we want to have a file that can be locked, yet we do not want to open it locked from the beginning. For example if we want to print into a log file, usually we want to lock that file only when we print into it. Yet, it might be that when we open the file in the beginning we do not print into it immediately. In that case we will prefer to open the file as unlocked, and later we will lock it when needed. The default value of the <i>lock</i> option is 1.</dd>
</dl>
<p>There might be extra options that are used by one of the derived classes. So according to the scheme you choose to use, please look in the manual page of the class that implement that scheme.</p>
<p>Finally, some information that is connected to a certain scheme will be found in the classes that are derived from this class. For example, compatibility issues will be discussed in each derived classes.</p>
<p>The classes that currently implement the interface that <b>IO::LockedFile</b> defines are:</p>
<dl> 
<dt>•</dt> 
<dd><b>IO::LockedFile::Flock</b></dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( FILENAME [,MODE [,PERMS]] )</dt> 
<dd>Creates an object that belong to one of the derived classes of &quot;IO::LockedFile&quot;. If it receives any parameters, they are passed to the method &quot;open&quot;. if the &quot;open&quot; fails, the object is destroyed. Otherwise, it is returned to the caller. The object will be the file handle of that opened file.</dd> 
<dt>new ( OPTIONS, FILENAME [,MODE [,PERMS]] )</dt> 
<dd>This version of the constructor is the same as above, with the difference that we send as the first parameter a reference to a hash - OPTIONS. This hash let us change for this object only, the options from the default options. So for example if we want to change the <i>lock</i> option from its default we can do it as follow: <br/> $file = new IO::LockedFile( { lock =&gt; 0 }, <br/> &quot;&gt;locked_later.txt&quot; );</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>open ( FILENAME [,MODE [,PERMS]] )</dt> 
<dd>The method let us open the file FILENAME. By default, the file will be opened as a locked file, and if the file that is opened is already locked, the method will not return until the file is unlocked. Of course this default behavior can be controlled by setting other options. The object will be the file handle of that opened file. The parameters that should be provided to this method are the same as the parameters that the method &quot;open&quot; of <b>IO::File</b> accepts. (like &quot;&gt;file.txt&quot; for example). Note that the open method checks if the file is opened for reading or for writing, and only then calls the lock method of the derived class that is being used. This way, for example, when using the <b>Flock</b> scheme, the lock will be a shared lock for a file that is being read, and exclusive lock for a file that is opened to be write.</dd> 
<dt>close ( )</dt> 
<dd>The file will be closed and unlocked. The method returns the same as the close method of <b>IO::File</b>.</dd> 
<dt>lock ( )</dt> 
<dd>Practically this method does nothing, and returns 1 (true). This method will be overridden by the derived class that implements the scheme we use. When it is overridden, the method suppose to lock the file according to the scheme we use. If the file is already locked, and the <i>block</i> option is 1 (true), the method will not return until the file is unlocked, and locked again by the method. If the <i>block</i> option is 0 (false), the method will return 0 immediately. Besides, the lock method is aware if the file was opened for reading or for writing. Thus, for example, when using the <b>Flock</b> scheme, the method will create a shared lock for a file that is being read, and exclusive lock for a file that is opened to be write.</dd> 
<dt>unlock ( )</dt> 
<dd>Practically this method does nothing, and returns 1 (true). This method will be overridden by the derived class that implements the scheme we use. When it is overridden, the method suppose to unlock the file according to the scheme we use, and return 1 (true) on success and 0 (false) on failure.</dd> 
<dt>have_lock ( )</dt> 
<dd>Will return 1 (true) if the file is already locked by this object. Will return 0 (false) otherwise. Note that this will not tell us anything about the situation of the file itself - thus we should not use this method in order to check if the file is locked by someone else.</dd> 
<dt>print ( )</dt> 
<dd>This method is exactly like the &quot;print&quot; method of <b>IO::Handle</b>, with the difference that when using this method, if the file is unlocked, then before printing to it, it will be locked and afterward it will be unlocked.</dd> 
<dt>truncate ( )</dt> 
<dd>This method is exactly like the &quot;truncate&quot; method of <b>IO::Handle</b>, with the difference that when using this method, if the file is unlocked, then before truncating it, it will be locked and afterward it will be unlocked.</dd> 
<dt>is_writable ( )</dt> 
<dd>This method will return 1 (true) if the file was opened to write. Will return 0 (false) otherwise.</dd> 
<dt>should_block ( )</dt> 
<dd>This method will return 1 (true) if the block option set to 1. Will return 0 (false) otherwise.</dd> 
<dt>should_lock ( )</dt> 
<dd>This method will return 1 (true) if the lock option set to 1. Will return 0 (false) otherwise.</dd> 
<dt>get_scheme ( )</dt> 
<dd>This method will return the name of the scheme that is currently used.</dd>
</dl> <h2>AUTHORS</h2>
<p>Rani Pinchuk, rani@cpan.org</p>
<p>Rob Napier, rnapier@employees.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2002 Ockham Technology N.V. &amp; Rani Pinchuk. All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>IO::File</b>(3), <b>IO::LockedFile::Flock</b>(3)</p>
