---
title: "IPC::Msg(3)"
name: "ipc-msg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-msg/"
description: "IPC::Msg – SysV Msg IPC object class"
---

<p>IPC::Msg – SysV Msg IPC object class</p> <h2>SYNOPSIS</h2>
<pre><code>    use IPC::SysV qw(IPC_PRIVATE S_IRUSR S_IWUSR);
    use IPC::Msg;
    $msg = IPC::Msg-&gt;new(IPC_PRIVATE, S_IRUSR | S_IWUSR);
    $msg-&gt;snd($msgtype, $msgdata);
    $msg-&gt;rcv($buf, 256);
    $ds = $msg-&gt;stat;
    $msg-&gt;remove;</code></pre><h2>DESCRIPTION</h2>
<p>A class providing an object based interface to SysV IPC message queues.</p> <h2>METHODS</h2>
<dl> 
<dt>new ( KEY , FLAGS )</dt> 
<dd>Creates a new message queue associated with &quot;KEY&quot;. A new queue is created if</dd>
</dl> <ul> <li>&quot;KEY&quot; is equal to &quot;IPC_PRIVATE&quot;</li> <li>&quot;KEY&quot; does not already have a message queue associated with it, and &quot;<i>FLAGS</i> &amp; IPC_CREAT&quot; is true.</li>
</ul> <p>On creation of a new message queue &quot;FLAGS&quot; is used to set the permissions. Be careful not to set any flags that the Sys V IPC implementation does not allow: in some systems setting execute bits makes the operations fail.</p> <dl> 
<dt>id</dt> 
<dd>Returns the system message queue identifier.</dd> 
<dt>rcv ( BUF, LEN [, TYPE [, FLAGS ]] )</dt> 
<dd>Read a message from the queue. Returns the type of the message read. See <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2). The BUF becomes tainted.</dd> 
<dt>remove</dt> 
<dd>Remove and destroy the message queue from the system.</dd> 
<dt>set ( STAT )</dt> 
 
<dt>set ( NAME =&gt; VALUE [, NAME =&gt; VALUE ...] )</dt> 
<dd>&quot;set&quot; will set the following values of the &quot;stat&quot; structure associated with the message queue.  <pre>    uid
    gid
    mode (oly the permission bits)
    qbytes
    </pre> <p>&quot;set&quot; accepts either a stat object, as returned by the &quot;stat&quot; method, or a list of <i>name</i>-<i>value</i> pairs.</p> </dd> 
<dt>snd ( TYPE, MSG [, FLAGS ] )</dt> 
<dd>Place a message on the queue with the data from &quot;MSG&quot; and with type &quot;TYPE&quot;. See <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2).</dd> 
<dt>stat</dt> 
<dd>Returns an object of type &quot;IPC::Msg::stat&quot; which is a sub-class of &quot;Class::Struct&quot;. It provides the following fields. For a description of these fields see you system documentation.  <pre>    uid
    gid
    cuid
    cgid
    mode
    qnum
    qbytes
    lspid
    lrpid
    stime
    rtime
    ctime
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>IPC::SysV, Class::Struct</p> <h2>AUTHORS</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;, Marcus Holland-Moritz &lt;mhx@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Version 2.x, Copyright (C) 2007-2013, Marcus Holland-Moritz.</p>
<p>Version 1.x, Copyright (c) 1997, Graham Barr.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
