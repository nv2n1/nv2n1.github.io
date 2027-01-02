---
title: "Net::Write::Layer2(3)"
name: "net-write-layer2"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-write-layer2/"
description: "Net::Write::Layer2 – object for a link layer (layer 2) descriptor"
---

<p>Net::Write::Layer2 – object for a link layer (layer 2) descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Write::Layer2;
   my $desc = Net::Write::Layer2-&gt;new(
      dev =&gt; 'eth0',
   );
   $desc-&gt;open;
   $desc-&gt;send('G'x666);
   $desc-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>This is the class for creating a layer 2 descriptor.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>dev</b></dt> 
<dd>The string specifying network interface to use. <p>Under Unix-like systems, this is in this format: \w+\d+ (example: eth0).</p> <p>Under Windows systems, this is more complex; example: \Device\NPF_{0749A9BC-C665-4C55-A4A7-34AC2FBAB70F}</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>Object constructor. You MUST pass a valid <b>dev</b> attribute. There is no default value. Returns undef on error.</dd> 
<dt><b>open</b></dt> 
<dd>Open the interface. Returns undef on error.</dd> 
<dt><b>send</b> (scalar)</dt> 
<dd>Send raw data to the network.</dd> 
<dt><b>close</b></dt> 
<dd>Close the descriptor.</dd>
</dl> <h2>CAVEATS</h2>
<p>Writing junk to loopback interface on BSD systems will not work.</p> <h2>SEE ALSO</h2>
<p>Net::Write::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2015, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
