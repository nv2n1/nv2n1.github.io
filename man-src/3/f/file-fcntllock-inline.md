---
title: "File::FcntlLock::Inline(3)"
name: "file-fcntllock-inline"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-fcntllock-inline/"
description: "File::FcntlLock – File locking with fcntl(2)"
---

<p>File::FcntlLock – File locking with <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p>
<p>This text also documents the following sub-packages:</p>
<dl> 
<dt>File::FcntlLock::XS</dt> 
 
<dt>File::FcntlLock::Pure</dt> 
 
<dt>File::FcntlLock::Inline</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>  use File::FcntlLock;
  my $fs = new File::FcntlLock;
  $fs-&gt;l_type( F_RDLCK );
  $fs-&gt;l_whence( SEEK_CUR );
  $fs-&gt;l_start( 100 );
  $fs-&gt;l_len( 123 );
  open my $fh, '&lt;', 'file_name' or die "Can't open file: $!\n";
  $fs-&gt;lock( $fh, F_SETLK )
      or print "Locking failed: " . $fs-&gt;error . "\n";
  $fs-&gt;l_type( F_UNLCK );
  $fs-&gt;lock( $fh, F_SETLK )
      or print "Unlocking failed: " . $fs-&gt;error . "\n";</code></pre><h2>DESCRIPTION</h2>
<p>File locking in Perl is usually done using the &quot;flock&quot; function. Unfortunately, this only allows locks on whole files and is often implemented in terms of the <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) system function which has some shortcomings (especially concerning locks on remotely mounted file systems) and slightly different behaviour than <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p>
<p>Using this module file locking via <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) can be done (obviously, this restricts the use of the module to systems that have a <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) system call). Before a file (or parts of a file) can be locked, an object simulating a flock structure, containing information in a binary format to be passed to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) for locking requests, must be created and its properties set. Afterwards, by calling the <b>lock()</b> method a lock can be set and removed or it can be determined if and which process currently holds the lock.</p>
<p>File::FcntlLock (or its alias File::FcntlLock::XS) uses a shared library, build during installation, to call the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) system function directly. If this is unsuitable there are two alternatives, File::FcntlLock::Pure and File::FcntlLock::Inline. Both call the Perl &quot;fcntl&quot; function instead and use Perl code to assemble and disassemble the structure. For this at some time the (system-dependent) binary layout of the flock structure must have been determined via a program written in C. The difference between File::FcntlLock::Pure and File::FcntlLock::Inline is that for the former this happened when the package is installed while for the latter it is done each time the package is loaded (e.g., with &quot;use&quot;). Thus, for File::FcntlLock::Inline to work a C compiler must be available. There are some minor differences in the functionality and the behaviour on passing the method for locking invalid arguments to be described below.</p> <h3>Creating objects</h3>
<dl> 
<dt>new()</dt> 
<dd>To create a new object, representing a flock structure, call <b>new()</b>:  <pre>  $fs = new File::FcntlLock;
    </pre> <p>The object has a number of properties, reflecting the members of the flock structure to be passed to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) (see below). Per default on object creation the l_type property is set to &quot;F_RDLCK&quot;, l_whence to &quot;SEEK_SET&quot;, and both l_start and l_len to 0, i.e., the settings for a read lock on the whole file.</p> <p>These defaults can be overruled by passing the <b>new()</b> method a set of key-value pairs to initialize the objects properties, e.g. use</p>  <pre>  $fs = new File::FcntlLock( l_type   =&gt; F_WRLCK,
                             l_whence =&gt; SEEK_SET,
                             l_start  =&gt; 0,
                             l_len    =&gt; 100 );
    </pre> <p>if you intend to obtain a write lock for the first 100 bytes of a file.</p> </dd>
</dl> <h3>Object properties</h3>
<p>Once the object simulating the flock structure has been created the following methods allow to query and, in most cases, to also modify its properties.</p>
<dl> 
<dt>l_type()</dt> 
<dd>If called without an argument the method returns the current setting of the lock type, otherwise the lock type is set to the argument's value which must be either &quot;F_RDLCK&quot;, &quot;F_WRLCK&quot; or &quot;F_UNLCK&quot; (for read lock, write lock or unlock).</dd> 
<dt>l_whence()</dt> 
<dd>This method sets, when called with an argument, the l_whence property of the flock object, determining if the l_start value is relative to the start of the file, to the current position in the file or to the end of the file. These values are &quot;SEEK_SET&quot;, &quot;SEEK_CUR&quot; and &quot;SEEK_END&quot; (also see the man page for <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2)). If called with no argument the current value of the property is returned.</dd> 
<dt>l_start()</dt> 
<dd>Queries or sets the start position (offset) of the lock in the file according to the mode selected by the l_whence member. See also the man page for <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2).</dd> 
<dt>l_len()</dt> 
<dd>Queries or sets the length of the region (in bytes) in the file to be locked. A value of 0 is interpreted to mean a lock, starting at &quot;l_start&quot;, to the end of the file. E.g., a lock obtained with l_whence set to &quot;SEEK_SET&quot; and both l_start and l_len set to 0 locks the complete file. <p>According to SUSv3 support for negative values for l_len are permitted, resulting in a lock ranging from &quot;l_start+l_len&quot; up to and including &quot;l_start-1&quot;. But not all systems support negative values for l_len and will return an error when you try to obtain such a lock, so please read the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) man page of the system carefully for details.</p> </dd> 
<dt>l_pid()</dt> 
<dd>If a call of the <b>lock()</b> method with &quot;F_GETLK&quot; indicates that another process is holding the lock (in which case the l_type property will be either &quot;F_WRLCK&quot; or &quot;F_RDLCK&quot;) a call of the <b>l_pid()</b> method returns the PID of the process holding the lock. This method does not accept any arguments.</dd>
</dl> <h3>Locking</h3>
<p>After having set up the object representing a flock structure one can then try to obtain a lock, release it or determine the current holder of the lock by invoking the <b>lock()</b> method:</p>
<dl> 
<dt>lock()</dt> 
<dd>This method expects two arguments. The first one is a file handle (or typeglob). File::FcntlLock, and thus File::FcntlLock::XS (<b>but</b> <b>neither</b> File::FcntlLock::Pure <b>nor</b> File::FcntlLock::Inline), also accepts a &quot;raw&quot; integer file descriptor. The second argument is a flag indicating the action to be taken. So call it as in  <pre>  $fs-&gt;lock( $fh, F_SETLK );
    </pre> <p>There are three values that can be used as the second argument:</p> </dd>
</dl> <dl> 
<dt>&quot;F_SETLK&quot;</dt> 
<dd>With &quot;F_SETLK&quot; the <b>lock()</b> method tries to obtain a lock (when l_type is set to either &quot;F_WRLCK&quot; or &quot;F_RDLCK&quot;) or releases it (if l_type is set to &quot;F_UNLCK&quot;). If an attempt is made to obtain a lock but a lock is already being held by some other process the method returns &quot;undef&quot; and &quot;errno&quot; is set to &quot;EACCESS&quot; or &quot;EAGAIN&quot; (please see the the man page for <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) for more details).</dd> 
<dt>&quot;F_SETLKW&quot;</dt> 
<dd>is similar to &quot;F_SETLK&quot;, but instead of returning an error if the lock can't be obtained immediately it puts the calling process to sleep, i.e., it blocks, until the lock is obtained at some later time. If a signal is received while waiting for the lock the method returns &quot;undef&quot; and &quot;errno&quot; is set to &quot;EINTR&quot;.</dd> 
<dt>&quot;F_GETLK&quot;</dt> 
<dd>With &quot;F_GETLK&quot; the <b>lock()</b> method determines if and which process currently is holding the lock. If there's no other lock the l_type property will be set to &quot;F_UNLCK&quot;. Otherwise the flock structure object is set to the values that would prevent us from obtaining a lock. There may be several processes that keep us from getting a lock, including some that themselves are blocked waiting to obtain a lock. &quot;F_GETLK&quot; will only make details of one of these processes visible, and one has no control over which process this is.</dd>
</dl> <p>On success the <b>lock()</b> method returns the string &quot;0 but true&quot;, i.e., a value that is true in boolean but 0 in numeric context. If the method fails (as indicated by an &quot;undef&quot; return value) you can either immediately evaluate the error number (using $!, $ERRNO or $OS_ERROR) or check for it via the methods discussed below at some later time.</p> <h3>Error handling</h3>
<p>There are minor differences between File::FcntlLock on the one hand and File::FcntlLock::Pure and File::FcntlLock::Inline on the other, due to the first calling the system function <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) directly while the latter two invoke the Perl &quot;fcntl&quot; function. Perl's &quot;fcntl&quot; function already returns a Perl error on some types of invalid arguments. In contrast File::FcntlLock passes them on to the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) system call and then returns the systems response to the caller.</p>
<p>There are three methods for obtaining information about the reason the a call of the <b>lock()</b> method failed:</p>
<dl> 
<dt>lock_errno()</dt> 
<dd>Returns the &quot;errno&quot; error number from the latest call of <b>lock()</b>. If the last call did not result in an error &quot;undef&quot; is returned.</dd> 
<dt>error()</dt> 
<dd>Returns a short description of the error that happened during the latest call of <b>lock()</b>. Please take the messages with a grain of salt, they represent what SUSv3 (IEEE 1003.1-2001) and the Linux, TRUE64, OpenBSD3 and Solaris8 man pages tell what the error numbers mean. There could be differences (and additional error numbers) on other systems. If there was no error the method returns &quot;undef&quot;.</dd> 
<dt>system_error()</dt> 
<dd>While the <b>error()</b> method tries to return a string with some direct relevance to the locking operation (i.e., &quot;File or segment already locked by other process(es)&quot; instead of &quot;Permission denied&quot;) this method returns the &quot;normal&quot; system error message associated with &quot;errno&quot;. The method returns &quot;undef&quot; if there was no error.</dd>
</dl> <h3>EXPORT</h3>
<p>The package exports the following constants:</p>
<dl> 
<dt>F_GETLK F_SETLK F_SETLKW</dt> 
 
<dt>F_RDLCK F_WRLCK F_UNLCK</dt> 
 
<dt>SEEK_SET SEEK_CUR SEEK_END</dt> 

</dl> <h2>INCOMPATIBILITIES</h2>
<p>Obviously, this module requires that there's a <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) system call. Note also that under certain circumstances the File::FcntlLock::Pure and File::FcntlLock::Inline modules may not have been installed. This happens on 32-bit systems that use 64-bit integers in their flock structure but where the installed Perl version doesn't support the 'q' format for its &quot;pack&quot; and &quot;unpack&quot; functions.</p> <h2>CREDITS</h2>
<p>Thanks to Mark Jason Dominus and Benjamin Goldberg for helpful discussions, code examples and encouragement. Glenn Herteg pointed out several problems and also helped improve the documentation. Julian Moreno Patino helped correcting the documentation and pointed out problems arising on GNU Hurd which seems to have only very rudimentary support for locking with <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2). Niko Tyni and Guillem Jover encouraged and helped with implementing alternatives to an XS-only approach which hopefully will make the module more useful under certain circumstances.</p> <h2>AUTHOR</h2>
<p>Jens Thoms Toerring &lt;jt@toerring.de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2).</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
