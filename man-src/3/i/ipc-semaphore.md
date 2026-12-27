---
title: "IPC::Semaphore(3)"
name: "ipc-semaphore"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-semaphore/"
description: "IPC::Semaphore – SysV Semaphore IPC object class"
---

<p>IPC::Semaphore – SysV Semaphore IPC object class</p> <h2>SYNOPSIS</h2>
<pre><code>    use IPC::SysV qw(IPC_PRIVATE S_IRUSR S_IWUSR IPC_CREAT);
    use IPC::Semaphore;
    $sem = IPC::Semaphore-&gt;new(IPC_PRIVATE, 10, S_IRUSR | S_IWUSR | IPC_CREAT);
    $sem-&gt;setall( (0) x 10);
    @sem = $sem-&gt;getall;
    $ncnt = $sem-&gt;getncnt;
    $zcnt = $sem-&gt;getzcnt;
    $ds = $sem-&gt;stat;
    $sem-&gt;remove;</code></pre><h2>DESCRIPTION</h2>
<p>A class providing an object based interface to SysV IPC semaphores.</p> <h2>METHODS</h2>
<dl> 
<dt>new ( KEY , NSEMS , FLAGS )</dt> 
<dd>Create a new semaphore set associated with &quot;KEY&quot;. &quot;NSEMS&quot; is the number of semaphores in the set. A new set is created if</dd>
</dl> <ul> <li>&quot;KEY&quot; is equal to &quot;IPC_PRIVATE&quot;</li> <li>&quot;KEY&quot; does not already have a semaphore identifier associated with it, and &quot;<i>FLAGS</i> &amp; IPC_CREAT&quot; is true.</li>
</ul> <p>On creation of a new semaphore set &quot;FLAGS&quot; is used to set the permissions. Be careful not to set any flags that the Sys V IPC implementation does not allow: in some systems setting execute bits makes the operations fail.</p> <dl> 
<dt>getall</dt> 
<dd>Returns the values of the semaphore set as an array.</dd> 
<dt>getncnt ( SEM )</dt> 
<dd>Returns the number of processes waiting for the semaphore &quot;SEM&quot; to become greater than its current value</dd> 
<dt>getpid ( SEM )</dt> 
<dd>Returns the process id of the last process that performed an operation on the semaphore &quot;SEM&quot;.</dd> 
<dt>getval ( SEM )</dt> 
<dd>Returns the current value of the semaphore &quot;SEM&quot;.</dd> 
<dt>getzcnt ( SEM )</dt> 
<dd>Returns the number of processes waiting for the semaphore &quot;SEM&quot; to become zero.</dd> 
<dt>id</dt> 
<dd>Returns the system identifier for the semaphore set.</dd> 
<dt>op ( OPLIST )</dt> 
<dd>&quot;OPLIST&quot; is a list of operations to pass to &quot;semop&quot;. &quot;OPLIST&quot; is a concatenation of smaller lists, each which has three values. The first is the semaphore number, the second is the operation and the last is a flags value. See <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2) for more details. For example  <pre>    $sem-&gt;op(
        0, -1, IPC_NOWAIT,
        1,  1, IPC_NOWAIT
    );
    </pre> </dd> 
<dt>remove</dt> 
<dd>Remove and destroy the semaphore set from the system.</dd> 
<dt>set ( STAT )</dt> 
 
<dt>set ( NAME =&gt; VALUE [, NAME =&gt; VALUE ...] )</dt> 
<dd>&quot;set&quot; will set the following values of the &quot;stat&quot; structure associated with the semaphore set.  <pre>    uid
    gid
    mode (only the permission bits)
    </pre> <p>&quot;set&quot; accepts either a stat object, as returned by the &quot;stat&quot; method, or a list of <i>name</i>-<i>value</i> pairs.</p> </dd> 
<dt>setall ( VALUES )</dt> 
<dd>Sets all values in the semaphore set to those given on the &quot;VALUES&quot; list. &quot;VALUES&quot; must contain the correct number of values.</dd> 
<dt>setval ( N , VALUE )</dt> 
<dd>Set the &quot;N&quot;th value in the semaphore set to &quot;VALUE&quot;</dd> 
<dt>stat</dt> 
<dd>Returns an object of type &quot;IPC::Semaphore::stat&quot; which is a sub-class of &quot;Class::Struct&quot;. It provides the following fields. For a description of these fields see your system documentation.  <pre>    uid
    gid
    cuid
    cgid
    mode
    ctime
    otime
    nsems
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>IPC::SysV, Class::Struct, <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2)</p> <h2>AUTHORS</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;, Marcus Holland-Moritz &lt;mhx@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Version 2.x, Copyright (C) 2007-2013, Marcus Holland-Moritz.</p>
<p>Version 1.x, Copyright (c) 1997, Graham Barr.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
