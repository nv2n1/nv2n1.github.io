---
title: "Net::Frame::Dump::Writer(3)"
name: "net-frame-dump-writer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-dump-writer/"
description: "Net::Frame::Dump::Writer – tcpdump like implementation, writer mode"
---

<p>Net::Frame::Dump::Writer – tcpdump like implementation, writer mode</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Dump::Writer;
   my $oDump = Net::Frame::Dump::Writer-&gt;new(
      file       =&gt; 'new-file.pcap',
      firstLayer =&gt; 'ETH',
   );
   $oDump-&gt;start;
   $oDump-&gt;write({ timestamp =&gt; '10.10', raw =&gt; ('A' x 14) });
   $oDump-&gt;stop;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a pcap file builder. You will be able to create frames, then write them in the pcap file format to a file.</p> <h2>ATTRIBUTES</h2>
<p>The following are inherited attributes:</p>
<dl> 
<dt><b>file</b></dt> 
<dd>Name of the .pcap file to generate.</dd> 
<dt><b>overwrite</b></dt> 
<dd>Overwrites a .pcap file that already exists. Default to not.</dd> 
<dt><b>append</b></dt> 
<dd>Append new frames to an existing pcap file. Create it if does not exists yet.</dd> 
<dt><b>firstLayer</b></dt> 
<dd>Stores information about the first layer type. It is used to write .pcap file header information.</dd> 
<dt><b>isRunning</b></dt> 
<dd>Returns true if a call to <b>start</b> has been done, false otherwise or if a call to <b>stop</b> has been done.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
 
<dt><b>new</b> (hash)</dt> 
<dd>Object constructor. You can pass attributes that will overwrite default ones. See <b>SYNOPSIS</b> for default values.</dd> 
<dt><b>start</b></dt> 
<dd>When you want to start writing frames to the file, call this method.</dd> 
<dt><b>stop</b></dt> 
<dd>When you want to stop writing frames to the file, call this method.</dd> 
<dt><b>write</b> ({ timestamp =&gt; $value, raw =&gt; $rawFrame })</dt> 
<dd>Takes a hashref as a parameter. This hashref MUST have timestamp and raw keys, with values. The raw data will be stored to the .pcap file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Dump</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2020, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
