---
title: "IPC::ShareLite(3)"
name: "ipc-sharelite"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-sharelite/"
description: "IPC::ShareLite – Lightweight interface to shared memory"
---

<p>IPC::ShareLite – Lightweight interface to shared memory</p> <h2>VERSION</h2>
<p>This document describes IPC::ShareLite version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>    use IPC::ShareLite;
    my $share = IPC::ShareLite-&gt;new(
        -key     =&gt; 1971,
        -create  =&gt; 'yes',
        -destroy =&gt; 'no'
    ) or die $!;
    $share-&gt;store( "This is stored in shared memory" );
    my $str = $share-&gt;fetch;</code></pre><h2>DESCRIPTION</h2>
<p>IPC::ShareLite provides a simple interface to shared memory, allowing data to be efficiently communicated between processes. Your operating system must support SysV IPC (shared memory and semaphores) in order to use this module.</p>
<p>IPC::ShareLite provides an abstraction of the shared memory and semaphore facilities of SysV IPC, allowing the storage of arbitrarily large data; the module automatically acquires and removes shared memory segments as needed. Storage and retrieval of data is atomic, and locking functions are provided for higher-level synchronization.</p>
<p>In many respects, this module is similar to IPC::Shareable. However, IPC::ShareLite does not provide a tied interface, does not (automatically) allow the storage of variables, and is written in C for additional speed.</p>
<p>Construct an IPC::ShareLite object by calling its constructor:</p>

<pre>    my $share = IPC::ShareLite-&gt;new(
        -key     =&gt; 1971,
        -create  =&gt; 'yes',
        -destroy =&gt; 'no'
    ) or die $!;
</pre>
<p>Once an instance has been created, data can be written to shared memory by calling the <b>store()</b> method:</p>

<pre>        $share-&gt;store(&quot;This is going in shared memory&quot;);
</pre>
<p>Retrieve the data by calling the <b>fetch()</b> method:</p>

<pre>        my $str = $share-&gt;fetch();
</pre>
<p>The <b>store()</b> and <b>fetch()</b> methods are atomic; any processes attempting to read or write to the memory are blocked until these calls finish. However, in certain situations, you'll want to perform multiple operations atomically. Advisory locking methods are available for this purpose.</p>
<p>An exclusive lock is obtained by calling the <b>lock()</b> method:</p>

<pre>        $share-&gt;lock();
</pre>
<p>Happily, the <b>lock()</b> method also accepts all of the flags recognized by the <b>flock()</b> system call. So, for example, you can obtain a shared lock like this:</p>

<pre>        $share-&gt;lock( LOCK_SH );
</pre>
<p>Or, you can make either type of lock non-blocking:</p>

<pre>        $share-&gt;lock( LOCK_EX|LOCK_NB );
</pre>
<p>Release the lock by calling the <b>unlock()</b> method:</p>

<pre>        $share-&gt;unlock;
</pre> <h2>METHODS</h2> <h3>&quot;new($key, $create, $destroy, $exclusive, $mode, $flags, $size)&quot;</h3>
<p>This is the constructor for IPC::ShareLite. It accepts both the positional and named parameter calling styles.</p>
<p>$key is an integer value used to associate data between processes. All processes wishing to communicate should use the same $key value. $key may also be specified as a four character string, in which case it will be converted to an integer value automatically. If $key is undefined, the shared memory will not be accessible from other processes.</p>
<p>$create specifies whether the shared memory segment should be created if it does not already exist. Acceptable values are 1, 'yes', 0, or 'no'.</p>
<p>$destroy indicates whether the shared memory segments and semaphores should be removed from the system once the object is destroyed. Acceptable values are 1, 'yes', 0, or 'no'.</p>
<p>If $exclusive is true, instantiation will fail if the shared memory segment already exists. Acceptable values are 1, 'yes', 0, or 'no'.</p>
<p>$mode specifies the permissions for the shared memory and semaphores. The default value is 0666.</p>
<p>$flags specifies the exact shared memory and semaphore flags to use. The constants IPC_CREAT, IPC_EXCL, and IPC_PRIVATE are available for import.</p>
<p>$size specifies the shared memory segment size, in bytes. The default size is 65,536 bytes, which is fairly portable. Linux, as an example, supports segment sizes of 4 megabytes.</p>
<p>The constructor croaks on error.</p> <h3>store( $scalar )</h3>
<p>This method stores $scalar into shared memory. $scalar may be arbitrarily long. Shared memory segments are acquired and released automatically as the data length changes. The only limits on the amount of data are the system-wide limits on shared memory pages (SHMALL) and segments (SHMMNI) as compiled into the kernel.</p>
<p>The method raises an exception on error.</p>
<p>Note that unlike IPC::Shareable, this module does not automatically allow references to be stored. Serializing all data is expensive, and is not always necessary. If you need to store a reference, you should employ the Storable module yourself. For example:</p>

<pre>    use Storable qw( freeze thaw );
    ...
        $hash = { red =&gt; 1, white =&gt; 1, blue =&gt; 1 };
    $share-&gt;store( freeze( $hash ) );
    ...
    $hash = thaw( $share-&gt;fetch );
</pre> <h3>&quot;fetch&quot;</h3>
<p>This method returns the data that was previously stored in shared memory. The empty string is returned if no data was previously stored.</p>
<p>The method raises an exception on error.</p> <h3>lock( $type )</h3>
<p>Obtains a lock on the shared memory. $type specifies the type of lock to acquire. If $type is not specified, an exclusive read/write lock is obtained. Acceptable values for $type are the same as for the <b>flock()</b> system call. The method returns true on success, and undef on error. For non-blocking calls (see below), the method returns 0 if it would have blocked.</p>
<p>Obtain an exclusive lock like this:</p>

<pre>        $share-&gt;lock( LOCK_EX ); # same as default
</pre>
<p>Only one process can hold an exclusive lock on the shared memory at a given time.</p>
<p>Obtain a shared lock this this:</p>

<pre>        $share-&gt;lock( LOCK_SH );
</pre>
<p>Multiple processes can hold a shared lock at a given time. If a process attempts to obtain an exclusive lock while one or more processes hold shared locks, it will be blocked until they have all finished.</p>
<p>Either of the locks may be specified as non-blocking:</p>

<pre>        $share-&gt;lock( LOCK_EX|LOCK_NB );
        $share-&gt;lock( LOCK_SH|LOCK_NB );
</pre>
<p>A non-blocking lock request will return 0 if it would have had to wait to obtain the lock.</p>
<p>Note that these locks are advisory (just like flock), meaning that all cooperating processes must coordinate their accesses to shared memory using these calls in order for locking to work. See the <b>flock()</b> call for details.</p>
<p>Locks are inherited through forks, which means that two processes actually can possess an exclusive lock at the same time. Don't do that.</p>
<p>The constants LOCK_EX, LOCK_SH, LOCK_NB, and LOCK_UN are available for import:</p>

<pre>        use IPC::ShareLite qw( :lock );
</pre>
<p>Or, just use the flock constants available in the Fcntl module.</p> <h3>&quot;unlock&quot;</h3>
<p>Releases any locks. This is actually equivalent to:</p>

<pre>        $share-&gt;lock( LOCK_UN );
</pre>
<p>The method returns true on success and undef on error.</p> <h3>&quot;version&quot;</h3>
<p>Each share has a version number that incrementents monotonically for each write to the share. When the share is initally created its version number will be 1.</p>

<pre>    my $num_writes = $share-&gt;version;
</pre> <h3>&quot;key&quot;</h3>
<p>Get a share's key.</p>

<pre>    my $key = $share-&gt;key;
</pre> <h3>&quot;create&quot;</h3>
<p>Get a share's create flag.</p> <h3>&quot;exclusive&quot;</h3>
<p>Get a share's exclusive flag.</p> <h3>&quot;flags&quot;</h3>
<p>Get a share's flag.</p> <h3>&quot;mode&quot;</h3>
<p>Get a share's mode.</p> <h3>&quot;size&quot;</h3>
<p>Get a share's segment size.</p> <h3>&quot;num_segments&quot;</h3>
<p>Get the number of segments in a share. The memory usage of a share can be approximated like this:</p>

<pre>    my $usage = $share-&gt;size * $share-&gt;num_segments;
</pre>
<p>$usage will be the memory usage rounded up to the next segment boundary.</p> <h3>&quot;destroy&quot;</h3>
<p>Get or set the share's destroy flag.</p> <h2>PERFORMANCE</h2>
<p>For a rough idea of the performance you can expect, here are some benchmarks. The tests were performed using the Benchmark module on a Cyrix PR166+ running RedHat Linux 5.2 with the 2.0.36 kernel, perl 5.005_02 using perl's malloc, and the default shared memory segment size. Each test was run 5000 times.</p>

<pre>        DATA SIZE (bytes)       TIME (seconds)  Op/Sec
 store  16384                   2               2500
 fetch  16384                   2               2500
 store  32768                   3               1666    
 fetch  32768                   3               1666    
 store  65536                   6               833
 fetch  65536                   5               1000    
 store  131072                  12              416     
 fetch  131072                  12              416     
 store  262144                  28              178     
 fetch  262144                  27              185     
 store  524288                  63              79      
 fetch  524288                  61              81
</pre>
<p>Most of the time appears to be due to memory copying. Suggestions for speed improvements are welcome.</p> <h2>PORTABILITY</h2>
<p>The module should compile on any system with SysV IPC and an ANSI C compiler, and should compile cleanly with the -pedantic and -Wall flags.</p>
<p>The module has been tested under Solaris, FreeBSD, and Linux. Testing on other platforms is needed.</p>
<p>If you encounter a compilation error due to the definition of the semun union, edit the top of sharestuff.c and undefine the semun definition. And then please tell me about it.</p>
<p>I've heard rumors that a SysV IPC interface has been constructed for Win32 systems. Support for it may be added to this module.</p>
<p>IPC::ShareLite does not understand the shared memory data format used by IPC::Shareable.</p> <h2>AUTHOR</h2>
<p>Copyright 1998-2002, Maurice Aubrey &lt;maurice@hevanet.com&gt;. All rights reserved.</p>
<p>This release by Andy Armstrong &lt;andy@hexten.net&gt;.</p>
<p>This module is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>Special thanks to Benjamin Sugars for developing the IPC::Shareable module.</p>
<p>See the Changes file for other contributors.</p> <h2>SEE ALSO</h2>
<p>IPC::Shareable, <b><a href="/docs/linux/man/2-ipc/">ipc</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), perl.</p>
