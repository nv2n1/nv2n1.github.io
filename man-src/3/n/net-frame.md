---
title: "Net::Frame(3)"
name: "net-frame"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame/"
description: "Net::Frame – the base framework for frame crafting"
---

<p>Net::Frame – the base framework for frame crafting</p> <h2>SYNOPSIS</h2>
<pre><code>   # Basic example, send a TCP SYN to a target, using all modules
   # the framework comprises. It also waits for the response, and 
   # prints it.
   my $target = '192.168.0.1';
   my $port   = 22;
   use Net::Frame::Device;
   use Net::Write::Layer3;
   use Net::Frame::Simple;
   use Net::Frame::Dump::Online;
   use Net::Frame::Layer::IPv4;
   use Net::Frame::Layer::TCP;
   my $oDevice = Net::Frame::Device-&gt;new(target =&gt; $target);
   my $ip4 = Net::Frame::Layer::IPv4-&gt;new(
      src =&gt; $oDevice-&gt;ip,
      dst =&gt; $target,
   );
   my $tcp = Net::Frame::Layer::TCP-&gt;new(
      dst     =&gt; $port,
      options =&gt; "\x02\x04\x54\x0b",
      payload =&gt; 'test',
   );
   my $oWrite = Net::Write::Layer3-&gt;new(dst =&gt; $target);
   my $oDump = Net::Frame::Dump::Online-&gt;new(dev =&gt; $oDevice-&gt;dev);
   $oDump-&gt;start;
   my $oSimple = Net::Frame::Simple-&gt;new(
      layers =&gt; [ $ip4, $tcp ],
   );
   $oWrite-&gt;open;
   $oSimple-&gt;send($oWrite);
   $oWrite-&gt;close;
   until ($oDump-&gt;timeout) {
      if (my $recv = $oSimple-&gt;recv($oDump)) {
         print "RECV:\n".$recv-&gt;print."\n";
         last;
      }
   }
   $oDump-&gt;stop;</code></pre><h2>DESCRIPTION</h2>
<p><b>Net::Frame</b> is a fork of <b>Net::Packet</b>. The goal here was to greatly simplify the use of the frame crafting framework. <b>Net::Packet</b> does many things undercover, and it was difficult to document all the thingies.</p>
<p>Also, <b>Net::Packet</b> may suffer from unease of use, because frames were assembled using layers stored in L2, L3, L4 and L7 attributes. <b>Net::Frame</b> removes all this, and is split into different modules, for those who only want to use part of the framework, and not whole framework.</p>
<p>Finally, anyone can create a layer, and put it on his CPAN space, because of the modularity <b>Net::Frame</b> offers. For an example, see <b>Net::Frame::Layer::ICMPv4</b> on my CPAN space.</p>
<p><b>Net::Frame</b> does ship with basic layers, to start playing.</p> <h2>SEE ALSO</h2>
<p>Net::Frame::Simple, Net::Frame::Device, Net::Frame::Layer, Net::Frame::Dump, Net::Frame::Layer::IPv4, Net::Frame::Layer::TCP, Net::Write</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
