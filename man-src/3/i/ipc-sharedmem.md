---
title: "IPC::SharedMem(3)"
name: "ipc-sharedmem"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-sharedmem/"
description: "IPC::SharedMem – SysV Shared Memory IPC object class"
---

<p>IPC::SharedMem – SysV Shared Memory IPC object class</p> <h2>SYNOPSIS</h2>
<pre><code>    use IPC::SysV qw(IPC_PRIVATE S_IRUSR S_IWUSR);
    use IPC::SharedMem;
    $shm = IPC::SharedMem-&gt;new(IPC_PRIVATE, 8, S_IRWXU);
    $shm-&gt;write(pack("S", 4711), 2, 2);
    $data = $shm-&gt;read(0, 2);
    $ds = $shm-&gt;stat;
    $shm-&gt;remove;</code></pre><h2>DESCRIPTION</h2>
<p>A class providing an object based interface to SysV IPC shared memory.</p> <h2>METHODS</h2>
<dl> 
<dt>new ( KEY , SIZE , FLAGS )</dt> 
<dd>Creates a new shared memory segment of &quot;SIZE&quot; bytes size associated with &quot;KEY&quot;. A new segment is created if</dd>
</dl> <ul> <li>&quot;KEY&quot; is equal to &quot;IPC_PRIVATE&quot;</li> <li>&quot;KEY&quot; does not already have a shared memory segment associated with it, and &quot;<i>FLAGS</i> &amp; IPC_CREAT&quot; is true.</li>
</ul> <p>On creation of a new shared memory segment &quot;FLAGS&quot; is used to set the permissions. Be careful not to set any flags that the Sys V IPC implementation does not allow: in some systems setting execute bits makes the operations fail.</p> <dl> 
<dt>id</dt> 
<dd>Returns the shared memory identifier.</dd> 
<dt>read ( POS, SIZE )</dt> 
<dd>Read &quot;SIZE&quot; bytes from the shared memory segment at &quot;POS&quot;. Returns the string read, or &quot;undef&quot; if there was an error. The return value becomes tainted. See shmread.</dd> 
<dt>write ( STRING, POS, SIZE )</dt> 
<dd>Write &quot;SIZE&quot; bytes to the shared memory segment at &quot;POS&quot;. Returns true if successful, or false if there is an error. See shmwrite.</dd> 
<dt>remove</dt> 
<dd>Remove the shared memory segment from the system or mark it as removed as long as any processes are still attached to it.</dd> 
<dt>is_removed</dt> 
<dd>Returns true if the shared memory segment has been removed or marked for removal.</dd> 
<dt>stat</dt> 
<dd>Returns an object of type &quot;IPC::SharedMem::stat&quot; which is a sub-class of &quot;Class::Struct&quot;. It provides the following fields. For a description of these fields see you system documentation.  <pre>    uid
    gid
    cuid
    cgid
    mode
    segsz
    lpid
    cpid
    nattch
    atime
    dtime
    ctime
    </pre> </dd> 
<dt>attach ( [FLAG] )</dt> 
<dd>Permanently attach to the shared memory segment. When a &quot;IPC::SharedMem&quot; object is attached, it will use memread and memwrite instead of shmread and shmwrite for accessing the shared memory segment. Returns true if successful, or false on error. See <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2).</dd> 
<dt>detach</dt> 
<dd>Detach from the shared memory segment that previously has been attached to. Returns true if successful, or false on error. See <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2).</dd> 
<dt>addr</dt> 
<dd>Returns the address of the shared memory that has been attached to in a format suitable for use with pack('P'). Returns &quot;undef&quot; if the shared memory has not been attached.</dd>
</dl> <h2>SEE ALSO</h2>
<p>IPC::SysV, Class::Struct</p> <h2>AUTHORS</h2>
<p>Marcus Holland-Moritz &lt;mhx@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Version 2.x, Copyright (C) 2007-2013, Marcus Holland-Moritz.</p>
<p>Version 1.x, Copyright (c) 1997, Graham Barr.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
