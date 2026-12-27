---
title: "IPC::SysV(3)"
name: "ipc-sysv"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-sysv/"
description: "IPC::SysV – System V IPC constants and system calls"
---

<p>IPC::SysV – System V IPC constants and system calls</p> <h2>SYNOPSIS</h2>
<pre><code>  use IPC::SysV qw(IPC_STAT IPC_PRIVATE);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IPC::SysV&quot; defines and conditionally exports all the constants defined in your system include files which are needed by the SysV IPC calls. Common ones include</p>

<pre>  IPC_CREAT IPC_EXCL IPC_NOWAIT IPC_PRIVATE IPC_RMID IPC_SET IPC_STAT
  GETVAL SETVAL GETPID GETNCNT GETZCNT GETALL SETALL
  SEM_A SEM_R SEM_UNDO
  SHM_RDONLY SHM_RND SHMLBA
</pre>
<p>and auxiliary ones</p>

<pre>  S_IRUSR S_IWUSR S_IRWXU
  S_IRGRP S_IWGRP S_IRWXG
  S_IROTH S_IWOTH S_IRWXO
</pre>
<p>but your system might have more.</p>
<dl> 
<dt>ftok( PATH )</dt> 
 
<dt>ftok( PATH, ID )</dt> 
<dd>Return a key based on PATH and ID, which can be used as a key for &quot;msgget&quot;, &quot;semget&quot; and &quot;shmget&quot;. See <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3). <p>If ID is omitted, it defaults to 1. If a single character is given for ID, the numeric value of that character is used.</p> </dd> 
<dt>shmat( ID, ADDR, FLAG )</dt> 
<dd>Attach the shared memory segment identified by ID to the address space of the calling process. See <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2). <p>ADDR should be &quot;undef&quot; unless you really know what you're doing.</p> </dd> 
<dt>shmdt( ADDR )</dt> 
<dd>Detach the shared memory segment located at the address specified by ADDR from the address space of the calling process. See <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2).</dd> 
<dt>memread( ADDR, VAR, POS, SIZE )</dt> 
<dd>Reads SIZE bytes from a memory segment at ADDR starting at position POS. VAR must be a variable that will hold the data read. Returns true if successful, or false if there is an error. <b>memread()</b> taints the variable.</dd> 
<dt>memwrite( ADDR, STRING, POS, SIZE )</dt> 
<dd>Writes SIZE bytes from STRING to a memory segment at ADDR starting at position POS. If STRING is too long, only SIZE bytes are used; if STRING is too short, nulls are written to fill out SIZE bytes. Returns true if successful, or false if there is an error.</dd>
</dl> <h2>SEE ALSO</h2>
<p>IPC::Msg, IPC::Semaphore, IPC::SharedMem, <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2)</p> <h2>AUTHORS</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;, Jarkko Hietaniemi &lt;jhi@iki.fi&gt;, Marcus Holland-Moritz &lt;mhx@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Version 2.x, Copyright (C) 2007-2013, Marcus Holland-Moritz.</p>
<p>Version 1.x, Copyright (c) 1997, Graham Barr.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
