---
title: "MCE::Channel::MutexFast(3)"
name: "mce-channel-mutexfast"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-channel-mutexfast/"
description: "MCE::Channel::MutexFast – Fast channel for producer(s) and many consumers"
---

<p>MCE::Channel::MutexFast – Fast channel for producer(s) and many consumers</p> <h2>VERSION</h2>
<p>This document describes MCE::Channel::MutexFast version 1.902</p> <h2>DESCRIPTION</h2>
<p>A channel class providing queue-like and two-way communication for processes and threads. Locking is handled using MCE::Mutex.</p>
<p>This is similar to MCE::Channel::Mutex but optimized for non-Unicode strings only. The main difference is that this module lacks freeze-thaw serialization. Non-string arguments become stringified; i.e. numbers and undef.</p>
<p>The API is described in MCE::Channel with the sole difference being &quot;send&quot; and &quot;send2&quot; handle one argument.</p>
<p>Current module available since MCE 1.877.</p>
<dl> 
<dt>new</dt> 
<dd> <pre> use MCE::Channel;
 # The default is tuned for one producer and many consumers.
 my $chnl_a = MCE::Channel-&gt;new( impl =&gt; 'MutexFast' );
 # Specify the 'mp' option for safe use by two or more producers
 # sending or receiving on the left side of the channel (i.e.
 # -&gt;enqueue/-&gt;send or -&gt;recv2/-&gt;recv2_nb).
 my $chnl_b = MCE::Channel-&gt;new( impl =&gt; 'MutexFast', mp =&gt; 1 );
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
