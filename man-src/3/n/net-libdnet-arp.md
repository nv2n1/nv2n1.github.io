---
title: "Net::Libdnet::Arp(3)"
name: "net-libdnet-arp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-libdnet-arp/"
description: "Net::Libdnet::Arp – high level API to access libdnet arp_* functions"
---

<p>Net::Libdnet::Arp – high level API to access libdnet arp_* functions</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Libdnet::Arp;
   my $h       = Net::Libdnet::Arp-&gt;new;
   my $mac     = $h-&gt;get('10.0.0.1');
   my $success = $h-&gt;add('10.0.0.1', '00:11:22:33:44:55');
   my $success = $h-&gt;delete('10.0.0.1', '00:11:22:33:44:55');
   my $data;
   $h-&gt;loop(\&amp;arp_print, \$data);
   sub arp_print {
      my ($e, $data) = @_;
      printf("%s at %s\n", $e-&gt;{arp_pa}, $e-&gt;{arp_ha});
   }</code></pre><h2>DESCRIPTION</h2>
<p>This modules is a higher level abstraction for libdnet arp_* functions.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> ()</dt> 
<dd>Returns an object to access arp cache table on success, undef otherwise.</dd> 
<dt><b>get</b> (scalar)</dt> 
<dd>Returns the mac address of specified IP address, undef otherwise.</dd> 
<dt><b>add</b> (scalar, scalar)</dt> 
<dd>Adds an entry to arp cache table. Returns 1 on success, undef otherwise. First parameter is the IP address, second is the mac address.</dd> 
<dt><b>delete</b> (scalar, scalar)</dt> 
<dd>Deletes an entry from arp cache table. Returns 1 on success, undef otherwise. First parameter is the IP address, second is the mac address.</dd> 
<dt><b>loop</b> (subref, [ scalarref ])</dt> 
<dd>Calls the specified sub ref for each entry in the arp cache table. The second optional parameter is a scalar ref, to store state information (if any).</dd>
</dl> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>You may distribute this module under the terms of the BSD license. See LICENSE file in the source distribution archive.</p>
<p>Copyright (c) 2008-2024, Patrice &lt;GomoR&gt; Auffret</p>
