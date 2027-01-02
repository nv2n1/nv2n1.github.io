---
title: "IO::Interface::Simple(3)"
name: "io-interface-simple"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-interface-simple/"
description: "IO::Interface::Simple – Perl extension for access to network card configuration information"
---

<p>IO::Interface::Simple – Perl extension for access to network card configuration information</p> <h2>SYNOPSIS</h2>
<pre><code> use IO::Interface::Simple;
 my $if1   = IO::Interface::Simple-&gt;new('eth0');
 my $if2   = IO::Interface::Simple-&gt;new_from_address('127.0.0.1');
 my $if3   = IO::Interface::Simple-&gt;new_from_index(1);
 my @interfaces = IO::Interface::Simple-&gt;interfaces;
 for my $if (@interfaces) {
    print "interface = $if\n";
    print "addr =      ",$if-&gt;address,"\n",
          "broadcast = ",$if-&gt;broadcast,"\n",
          "netmask =   ",$if-&gt;netmask,"\n",
          "dstaddr =   ",$if-&gt;dstaddr,"\n",
          "hwaddr =    ",$if-&gt;hwaddr,"\n",
          "mtu =       ",$if-&gt;mtu,"\n",
          "metric =    ",$if-&gt;metric,"\n",
          "index =     ",$if-&gt;index,"\n";
    print "is running\n"     if $if-&gt;is_running;
    print "is broadcast\n"   if $if-&gt;is_broadcast;
    print "is p-to-p\n"      if $if-&gt;is_pt2pt;
    print "is loopback\n"    if $if-&gt;is_loopback;
    print "is promiscuous\n" if $if-&gt;is_promiscuous;
    print "is multicast\n"   if $if-&gt;is_multicast;
    print "is notrailers\n"  if $if-&gt;is_notrailers;
    print "is noarp\n"       if $if-&gt;is_noarp;
  }</code></pre><h2>DESCRIPTION</h2>
<p>IO::Interface::Simple allows you to interrogate and change network interfaces. It has overlapping functionality with Net::Interface, but might compile and run on more platforms.</p> <h3>Class Methods</h3>
<dl> 
<dt>$interface = IO::Interface::Simple-&gt;new('eth0')</dt> 
<dd>Given an interface name, <b>new()</b> creates an interface object.</dd> 
<dt>@iflist = IO::Interface::Simple-&gt;interfaces;</dt> 
<dd>Returns a list of active interface objects.</dd> 
<dt>$interface = IO::Interface::Simple-&gt;new_from_address('192.168.0.1')</dt> 
<dd>Returns the interface object corresponding to the given address.</dd> 
<dt>$interface = IO::Interface::Simple-&gt;<b>new_from_index</b>(2)</dt> 
<dd>Returns the interface object corresponding to the given numeric index. This is only supported on BSD-ish platforms.</dd>
</dl> <h3>Object Methods</h3>
<dl> 
<dt>$name = $interface-&gt;name</dt> 
<dd>Get the name of the interface. The interface object is also overloaded so that if you use it in a string context it is the same as calling <b>name()</b>.</dd> 
<dt>$index = $interface-&gt;index</dt> 
<dd>Get the index of the interface. This is only supported on BSD-like platforms.</dd> 
<dt>$addr = $interface-&gt;address([$newaddr])</dt> 
<dd>Get or set the interface's address.</dd> 
<dt>$addr = $interface-&gt;broadcast([$newaddr])</dt> 
<dd>Get or set the interface's broadcast address.</dd> 
<dt>$addr = $interface-&gt;netmask([$newmask])</dt> 
<dd>Get or set the interface's netmask.</dd> 
<dt>$addr = $interface-&gt;hwaddr([$newaddr])</dt> 
<dd>Get or set the interface's hardware address.</dd> 
<dt>$addr = $interface-&gt;mtu([$newmtu])</dt> 
<dd>Get or set the interface's MTU.</dd> 
<dt>$addr = $interface-&gt;metric([$newmetric])</dt> 
<dd>Get or set the interface's metric.</dd> 
<dt>$flags = $interface-&gt;flags([$newflags])</dt> 
<dd>Get or set the interface's flags. These can be ANDed with the IFF constants exported by IO::Interface or Net::Interface in order to interrogate the state and capabilities of the interface. However, it is probably more convenient to use the broken-out methods listed below.</dd> 
<dt>$flag = $interface-&gt;is_running([$newflag])</dt> 
 
<dt>$flag = $interface-&gt;is_broadcast([$newflag])</dt> 
 
<dt>$flag = $interface-&gt;is_pt2pt([$newflag])</dt> 
 
<dt>$flag = $interface-&gt;is_loopback([$newflag])</dt> 
 
<dt>$flag = $interface-&gt;is_promiscuous([$newflag])</dt> 
 
<dt>$flag = $interface-&gt;is_multicast([$newflag])</dt> 
 
<dt>$flag = $interface-&gt;is_notrailers([$newflag])</dt> 
 
<dt>$flag = $interface-&gt;is_noarp([$newflag])</dt> 
<dd>Get or set the corresponding configuration parameters. Note that the operating system may not let you set some of these.</dd>
</dl> <h2>AUTHOR</h2>
<p>Lincoln D. Stein &lt;lincoln.stein@gmail.com&gt; Copyright 2001-2014, Lincoln D. Stein.</p>
<p>This library is distributed under the Perl Artistic License 2.0. Please see LICENSE for more information.</p> <h2>SUPPORT</h2>
<p>For feature requests, bug reports and code contributions, please use the GitHub repository at https://github.com/lstein/LibIO-Interface-Perl</p> <h2>SEE ALSO</h2>
<p>perl, IO::Socket, IO::Multicast), IO::Interface, Net::Interface</p>
