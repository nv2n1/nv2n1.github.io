---
title: "MCE::Channel::Mutex(3)"
name: "mce-channel-mutex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-channel-mutex/"
description: "MCE::Channel::Mutex – Channel for producer(s) and many consumers"
---

<p>MCE::Channel::Mutex – Channel for producer(s) and many consumers</p> <h2>VERSION</h2>
<p>This document describes MCE::Channel::Mutex version 1.902</p> <h2>DESCRIPTION</h2>
<p>A channel class providing queue-like and two-way communication for processes and threads. Locking is handled using MCE::Mutex.</p>
<p>The API is described in MCE::Channel.</p>
<dl> 
<dt>new</dt> 
<dd> <pre> use MCE::Channel;
 # The default is tuned for one producer and many consumers.
 my $chnl_a = MCE::Channel-&gt;new( impl =&gt; 'Mutex' );
 # Specify the 'mp' option for safe use by two or more producers
 # sending or receiving on the left side of the channel (i.e.
 # -&gt;enqueue/-&gt;send or -&gt;recv2/-&gt;recv2_nb).
 my $chnl_b = MCE::Channel-&gt;new( impl =&gt; 'Mutex', mp =&gt; 1 );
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
