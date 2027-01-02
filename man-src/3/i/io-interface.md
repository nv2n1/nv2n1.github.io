---
title: "IO::Interface(3)"
name: "io-interface"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-interface/"
description: "IO::Interface – Perl extension for access to network card configuration information"
---

<p>IO::Interface – Perl extension for access to network card configuration information</p> <h2>SYNOPSIS</h2>
<pre><code> # ======================
 # the new, preferred API
 # ======================
 use IO::Interface::Simple;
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
  }
  # ===========
  # the old API
  # ===========
  use IO::Socket;
  use IO::Interface qw(:flags);
  my $s = IO::Socket::INET-&gt;new(Proto =&gt; 'udp');
  my @interfaces = $s-&gt;if_list;
  for my $if (@interfaces) {
    print "interface = $if\n";
    my $flags = $s-&gt;if_flags($if);
    print "addr =      ",$s-&gt;if_addr($if),"\n",
          "broadcast = ",$s-&gt;if_broadcast($if),"\n",
          "netmask =   ",$s-&gt;if_netmask($if),"\n",
          "dstaddr =   ",$s-&gt;if_dstaddr($if),"\n",
          "hwaddr =    ",$s-&gt;if_hwaddr($if),"\n";
    print "is running\n"     if $flags &amp; IFF_RUNNING;
    print "is broadcast\n"   if $flags &amp; IFF_BROADCAST;
    print "is p-to-p\n"      if $flags &amp; IFF_POINTOPOINT;
    print "is loopback\n"    if $flags &amp; IFF_LOOPBACK;
    print "is promiscuous\n" if $flags &amp; IFF_PROMISC;
    print "is multicast\n"   if $flags &amp; IFF_MULTICAST;
    print "is notrailers\n"  if $flags &amp; IFF_NOTRAILERS;
    print "is noarp\n"       if $flags &amp; IFF_NOARP;
  }
  my $interface = $s-&gt;addr_to_interface('127.0.0.1');</code></pre><h2>DESCRIPTION</h2>
<p>IO::Interface adds methods to IO::Socket objects that allows them to be used to retrieve and change information about the network interfaces on your system. In addition to the object-oriented access methods, you can use a function-oriented style.</p>
<p>THIS API IS DEPRECATED. Please see IO::Interface::Simple for the preferred way to get and set interface configuration information.</p> <h3>Creating a Socket to Access Interface Information</h3>
<p>You must create a socket before you can access interface information. The socket does not have to be connected to a remote site, or even used for communication. The simplest procedure is to create a UDP protocol socket:</p>

<pre>  my $s = IO::Socket::INET-&gt;new(Proto =&gt; 'udp');
</pre>
<p>The various IO::Interface functions will now be available as methods on this socket.</p> <h3>Methods</h3>
<dl> 
<dt>@iflist = $s-&gt;if_list</dt> 
<dd>The <b>if_list()</b> method will return a list of active interface names, for example &quot;eth0&quot; or &quot;tu0&quot;. If no interfaces are configured and running, returns an empty list.</dd> 
<dt>$addr = $s-&gt;if_addr($ifname [,$newaddr])</dt> 
<dd><b>if_addr()</b> gets or sets the interface address. Call with the interface name to retrieve the address (in dotted decimal format). Call with a new address to set the interface. In the latter case, the routine will return a true value if the operation was successful.  <pre>  my $oldaddr = $s-&gt;if_addr('eth0');
  $s-&gt;if_addr('eth0','192.168.8.10') || die &quot;couldn't set address: $!&quot;;
    </pre> <p>Special case: the address of the pseudo-device &quot;any&quot; will return the IP address &quot;0.0.0.0&quot;, which corresponds to the INADDR_ANY constant.</p> </dd> 
<dt>$broadcast = $s-&gt;if_broadcast($ifname [,$newbroadcast]</dt> 
<dd>Get or set the interface broadcast address. If the interface does not have a broadcast address, returns undef.</dd> 
<dt>$mask = $s-&gt;if_netmask($ifname [,$newmask])</dt> 
<dd>Get or set the interface netmask.</dd> 
<dt>$dstaddr = $s-&gt;if_dstaddr($ifname [,$newdest])</dt> 
<dd>Get or set the destination address for point-to-point interfaces.</dd> 
<dt>$hwaddr = $s-&gt;if_hwaddr($ifname [,$newhwaddr])</dt> 
<dd>Get or set the hardware address for the interface. Currently only ethernet addresses in the form &quot;00:60:2D:2D:51:70&quot; are accepted.</dd> 
<dt>$flags = $s-&gt;if_flags($ifname [,$newflags])</dt> 
<dd>Get or set the flags for the interface. The flags are a bitmask formed from a series of constants. See &quot;Exportable constants&quot; below.</dd> 
<dt>$ifname = $s-&gt;addr_to_interface($ifaddr)</dt> 
<dd>Given an interface address in dotted form, returns the name of the interface associated with it. Special case: the INADDR_ANY address, 0.0.0.0 will return a pseudo-interface name of &quot;any&quot;.</dd>
</dl> <h3>EXPORT</h3>
<p>IO::Interface exports nothing by default. However, you can import the following symbol groups into your namespace:</p>

<pre>  :functions   Function-oriented interface (see below)
  :flags       Flag constants (see below)
  :all         All of the above
</pre> <h3>Function-Oriented Interface</h3>
<p>By importing the &quot;:functions&quot; set, you can access IO::Interface in a function-oriented manner. This imports all the methods described above into your namespace. Example:</p>

<pre>  use IO::Socket;
  use IO::Interface ':functions';
  my $sock = IO::Socket::INET-&gt;new(Proto=&gt;'udp');
  my @interfaces = if_list($sock);
  print &quot;address = &quot;,if_addr($sock,$interfaces[0]);
</pre> <h3>Exportable constants</h3>
<p>The &quot;:flags&quot; constant imports the following constants for use with the flags returned by <b>if_flags()</b>:</p>

<pre>  IFF_ALLMULTI
  IFF_AUTOMEDIA
  IFF_BROADCAST
  IFF_DEBUG
  IFF_LOOPBACK
  IFF_MASTER
  IFF_MULTICAST
  IFF_NOARP
  IFF_NOTRAILERS
  IFF_POINTOPOINT
  IFF_PORTSEL
  IFF_PROMISC
  IFF_RUNNING
  IFF_SLAVE
  IFF_UP
</pre>
<p>This example determines whether interface 'tu0' supports multicasting:</p>

<pre>  use IO::Socket;
  use IO::Interface ':flags';
  my $sock = IO::Socket::INET-&gt;new(Proto=&gt;'udp');
  print &quot;can multicast!\n&quot; if $sock-&gt;if_flags &amp; IFF_MULTICAST.
</pre> <h2>AUTHOR</h2>
<p>Lincoln D. Stein &lt;lincoln.stein@gmail.com&gt; Copyright 2001-2014, Lincoln D. Stein.</p>
<p>This library is distributed under the Perl Artistic License 2.0. Please see LICENSE for more information.</p> <h2>SUPPORT</h2>
<p>For feature requests, bug reports and code contributions, please use the GitHub repository at https://github.com/lstein/LibIO-Interface-Perl</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>IO::Socket</b>(3), <b>IO::Multicast</b>(3), IO::Interface::Simple</p>
