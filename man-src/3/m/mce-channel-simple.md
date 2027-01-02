---
title: "MCE::Channel::Simple(3)"
name: "mce-channel-simple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-channel-simple/"
description: "MCE::Channel::Simple – Channel tuned for one producer and one consumer"
---

<p>MCE::Channel::Simple – Channel tuned for one producer and one consumer</p> <h2>VERSION</h2>
<p>This document describes MCE::Channel::Simple version 1.902</p> <h2>DESCRIPTION</h2>
<p>A channel class providing queue-like and two-way communication for one process or thread on either end; no locking needed.</p>
<p>The API is described in MCE::Channel.</p>
<dl> 
<dt>new</dt> 
<dd> <pre> use MCE::Channel;
 my $chnl = MCE::Channel-&gt;new( impl =&gt; 'Simple' );
    </pre> </dd>
</dl> <h2>QUEUE-LIKE BEHAVIOR</h2>
<dl> 
<dt>enqueue</dt> 
 
<dt>dequeue</dt> 
 
<dt>dequeue_nb</dt> 
 
<dt>end</dt> 

</dl> <h2>TWO-WAY IPC - PRODUCER TO CONSUMER</h2>
<dl> 
<dt>send</dt> 
 
<dt>recv</dt> 
 
<dt>recv_nb</dt> 

</dl> <h2>TWO-WAY IPC - CONSUMER TO PRODUCER</h2>
<dl> 
<dt>send2</dt> 
 
<dt>recv2</dt> 
 
<dt>recv2_nb</dt> 

</dl> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
