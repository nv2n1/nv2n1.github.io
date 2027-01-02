---
title: "MCE::Mutex::Channel2(3)"
name: "mce-mutex-channel2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-mutex-channel2/"
description: "MCE::Mutex::Channel2 – Provides two mutexes using a single channel"
---

<p>MCE::Mutex::Channel2 – Provides two mutexes using a single channel</p> <h2>VERSION</h2>
<p>This document describes MCE::Mutex::Channel2 version 1.902</p> <h2>DESCRIPTION</h2>
<p>A socket implementation based on &quot;MCE::Mutex&quot;. The secondary lock is accessed by calling methods with the 2 suffix.</p>
<p>The API is described in MCE::Mutex.</p> <h3>construction</h3>
<dl> 
<dt>new</dt> 
<dd> <pre> my $mutex = MCE::Mutex-&gt;new( impl =&gt; 'Channel2' );
    </pre> </dd>
</dl> <h3>primary lock</h3>
<dl> 
<dt>lock</dt> 
 
<dt>lock_exclusive</dt> 
 
<dt>lock_shared</dt> 
 
<dt>guard_lock</dt> 
 
<dt>unlock</dt> 
 
<dt>synchronize</dt> 
 
<dt>enter</dt> 
 
<dt>timedwait</dt> 

</dl> <h3>secondary lock</h3>
<dl> 
<dt>lock2</dt> 
 
<dt>lock_exclusive2</dt> 
 
<dt>lock_shared2</dt> 
 
<dt>guard_lock2</dt> 
 
<dt>unlock2</dt> 
 
<dt>synchronize2</dt> 
 
<dt>enter2</dt> 
 
<dt>timedwait2</dt> 

</dl> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
