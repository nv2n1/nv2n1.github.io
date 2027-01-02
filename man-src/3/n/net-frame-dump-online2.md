---
title: "Net::Frame::Dump::Online2(3)"
name: "net-frame-dump-online2"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-dump-online2/"
description: "Net::Frame::Dump::Online2 – tcpdump like implementation, online mode and non-blocking"
---

<p>Net::Frame::Dump::Online2 – tcpdump like implementation, online mode and non-blocking</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Dump::Online2;
   #
   # Simply create a Dump object
   #
   my $oDump = Net::Frame::Dump::Online2-&gt;new(
      dev =&gt; 'eth0',
   );
   $oDump-&gt;start;
   # Gather frames
   while (1) {
      if (my $f = $oDump-&gt;next) {
         my $raw            = $f-&gt;{raw};
         my $firstLayerType = $f-&gt;{firstLayer};
         my $timestamp      = $f-&gt;{timestamp};
      }
   }
   $oDump-&gt;stop;
   #
   # Default parameters on creation
   #
   my $oDumpDefault = Net::Frame::Dump::Online2-&gt;new(
      timeoutOnNext =&gt; 3,
      timeout       =&gt; 0,
      promisc       =&gt; 0,
      snaplen       =&gt; 1514,
      file          =&gt; '',
      overwrite     =&gt; 0,
   );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a tcpdump-like program, for live capture from networks.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>dev</b></dt> 
<dd>The network interface to listen on. No default value.</dd> 
<dt><b>timeoutOnNext</b></dt> 
<dd>Each time you call <b>next</b> method, an internal counter is updated. This counter tells you if you have not received any data since <b>timeoutOnNext</b> seconds. When a timeout occurred, <b>timeout</b> is set to true.</dd> 
<dt><b>timeout</b></dt> 
<dd>When <b>timeoutOnNext</b> seconds has been reached, this variable is set to true, and never reset. See <b>timeoutReset</b> if you want to reset it.</dd> 
<dt><b>snaplen</b></dt> 
<dd>If you want to capture a different snaplen, set it a number. Default to 1514.</dd> 
<dt><b>promisc</b></dt> 
<dd>By default, interface is not put into promiscuous mode, set this parameter to true if you want it.</dd>
</dl>
<p>The following are inherited attributes:</p>
<dl> 
<dt><b>filter</b></dt> 
<dd>Pcap filter to use. Default to no filter.</dd> 
<dt><b>firstLayer</b></dt> 
<dd>Stores information about the first layer type contained on read frame. This attribute is filled only after a call to <b>start</b> method.</dd> 
<dt><b>isRunning</b></dt> 
<dd>Returns true if a call to <b>start</b> has been done, false otherwise or if a call to <b>stop</b> has been done.</dd> 
<dt><b>keepTimestamp</b></dt> 
<dd>Sometimes, when frames are captured and saved to a .pcap file, timestamps sucks. That is, you send a frame, and receive the reply, but your request appear to have been sent after the reply. So, to correct that, you can use <b>Net::Frame::Dump</b> own timestamping system. The default is 0. Set it manually to 1 if you need original .pcap frames timestamps.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
 
<dt><b>new</b> (hash)</dt> 
<dd>Object constructor. You can pass attributes that will overwrite default ones. See <b>SYNOPSIS</b> for default values.</dd> 
<dt><b>start</b></dt> 
<dd>When you want to start reading frames from network, call this method.</dd> 
<dt><b>stop</b></dt> 
<dd>When you want to stop reading frames from network, call this method.</dd> 
<dt><b>next</b></dt> 
<dd>Returns the next captured frame; undef if none awaiting. Each time this method is called, a comparison is done to see if no frame has been captured during <b>timeoutOnNext</b> number of seconds. If so, <b>timeout</b> attribute is set to 1 to reflect the pending timeout.</dd> 
<dt><b>store</b> (<b>Net::Frame::Simple</b> object)</dt> 
<dd>This method will store internally, sorted, the <b>Net::Frame::Simple</b> object passed as a single parameter. <b>getKey</b> methods, implemented in various <b>Net::Frame::Layer</b> objects will be used to efficiently retrieve (via <b>getKeyReverse</b> method) frames. <p>Basically, it is used to make <b>recv</b> method (from <b>Net::Frame::Simple</b>) to retrieve quickly the reply frame for a request frame.</p> </dd> 
<dt><b>getFramesFor</b> (<b>Net::Frame::Simple</b> object)</dt> 
<dd>This will return an array of possible reply frames for the specified <b>Net::Frame::Simple</b> object. For example, reply frames for a UDP probe will be all the frames which have the same source port and destination port as the request.</dd> 
<dt><b>flush</b></dt> 
<dd>Will flush stored frames, the one which have been stored via <b>store</b> method.</dd> 
<dt><b>timeoutReset</b></dt> 
<dd>Reset the internal timeout state (<b>timeout</b> attribute).</dd> 
<dt><b>getStats</b></dt> 
<dd>Tries to get packet statistics on an open descriptor. It returns a reference to a hash that has to following fields: <b>ps_recv</b>, <b>ps_drop</b>, <b>ps_ifdrop</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Dump</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2020, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
