---
title: "MCE::Channel::ThreadsFast(3)"
name: "mce-channel-threadsfast"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-channel-threadsfast/"
description: "MCE::Channel::ThreadsFast – Fast channel for producer(s) and many consumers"
---

<p>MCE::Channel::ThreadsFast – Fast channel for producer(s) and many consumers</p> <h2>VERSION</h2>
<p>This document describes MCE::Channel::ThreadsFast version 1.902</p> <h2>DESCRIPTION</h2>
<p>A channel class providing queue-like and two-way communication for threads only. Locking is handled using threads::shared.</p>
<p>This is similar to MCE::Channel::Threads but optimized for non-Unicode strings only. The main difference is that this module lacks freeze-thaw serialization. Non-string arguments become stringified; i.e. numbers and undef.</p>
<p>The API is described in MCE::Channel with the sole difference being &quot;send&quot; and &quot;send2&quot; handle one argument.</p>
<p>Current module available since MCE 1.877.</p>
<dl> 
<dt>new</dt> 
<dd> <pre> use MCE::Channel;
 # The default is tuned for one producer and many consumers.
 my $chnl_a = MCE::Channel-&gt;new( impl =&gt; 'ThreadsFast' );
 # Specify the 'mp' option for safe use by two or more producers
 # sending or receiving on the left side of the channel (i.e.
 # -&gt;enqueue/-&gt;send or -&gt;recv2/-&gt;recv2_nb).
 my $chnl_b = MCE::Channel-&gt;new( impl =&gt; 'ThreadsFast', mp =&gt; 1 );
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

</dl> <h2>LIMITATIONS</h2>
<p>The t/04_channel_threads tests are disabled on Unix platforms for Perl less than 5.10.1. Basically, the MCE::Channel::ThreadsFast implementation is not supported on older Perls unless the OS vendor applied upstream patches (i.e. works on RedHat/CentOS 5.x running Perl 5.8.x).</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
