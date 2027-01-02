---
title: "Net::Frame::Dump::Offline(3)"
name: "net-frame-dump-offline"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-dump-offline/"
description: "Net::Frame::Dump::Offline – tcpdump like implementation, offline mode"
---

<p>Net::Frame::Dump::Offline – tcpdump like implementation, offline mode</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Dump::Offline;
   #
   # Simple offline anaysis
   #
   my $oDump = Net::Frame::Dump::Offline-&gt;new(file =&gt; $file);
   $oDump-&gt;start;
   my $count = 0;
   while (my $h = $oDump-&gt;next) {
      my $f = Net::Frame::Simple-&gt;new(
         raw        =&gt; $h-&gt;{raw},
         firstLayer =&gt; $h-&gt;{firstLayer},
         timestamp  =&gt; $h-&gt;{timestamp},
      );
      my $len = length($h-&gt;{raw});
      print 'o Frame number: '.$count++." (length: $len)\n";
      print $f-&gt;print."\n";
   }
   $oDump-&gt;stop;
   #
   # Default parameters on creation
   #
   my $oDumpDefault = Net::Frame::Dump::Offline-&gt;new(
      file          =&gt; "netframe-tmp-$$.$int.pcap",
      filter        =&gt; '',
      isRunning     =&gt; 0,
      keepTimestamp =&gt; 0,
   );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a tcpdump-like program, for offline analysis.</p> <h2>ATTRIBUTES</h2>
<p>The following are inherited attributes:</p>
<dl> 
<dt><b>file</b></dt> 
<dd>Name of the .pcap file to read.</dd> 
<dt><b>filter</b></dt> 
<dd>Pcap filter to use. Default to no filter.</dd> 
<dt><b>firstLayer</b></dt> 
<dd>Stores information about the first layer type contained on read frame. This attribute is filled only after a call to <b>start</b> method.</dd> 
<dt><b>isRunning</b></dt> 
<dd>Returns true if a call to start has been done, false otherwise or if a call to stop has been done.</dd> 
<dt><b>keepTimestamp</b></dt> 
<dd>Sometimes, when frames are captured and saved to a .pcap file, timestamps sucks. That is, you send a frame, and receive the reply, but your request appear to have been sent after the reply. So, to correct that, you can use <b>Net::Frame::Dump</b> own timestamping system. The default is 0. Set it manually to 1 if you need original .pcap frames timestamps.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
 
<dt><b>new</b> (hash)</dt> 
<dd>Object constructor. You can pass attributes that will overwrite default ones. See <b>SYNOPSIS</b> for default values.</dd> 
<dt><b>start</b></dt> 
<dd>When you want to start reading frames from the file, call this method.</dd> 
<dt><b>stop</b></dt> 
<dd>When you want to stop reading frames from the file, call this method.</dd> 
<dt><b>next</b></dt> 
<dd>Returns the next captured frame; undef if no more frames are awaiting.</dd> 
<dt><b>store</b> (<b>Net::Frame::Simple</b> object)</dt> 
<dd>This method will store internally, sorted, the <b>Net::Frame::Simple</b> object passed as a single parameter. <b>getKey</b> methods, implemented in various <b>Net::Frame::Layer</b> objects will be used to efficiently retrieve (via <b>getKeyReverse</b> method) frames. <p>Basically, it is used to make <b>recv</b> method (from <b>Net::Frame::Simple</b>) to retrieve quickly the reply frame for a request frame.</p> </dd> 
<dt><b>getFramesFor</b></dt> 
<dd>This will return an array of possible reply frames for the specified <b>Net::Frame::Simple</b> object. For example, reply frames for a UDP probe will be all the frames which have the same source port and destination port as the request.</dd> 
<dt><b>flush</b></dt> 
<dd>Will flush stored frames, the one which have been stored via <b>store</b> method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Dump</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2020, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
