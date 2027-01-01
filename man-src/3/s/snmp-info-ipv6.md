---
title: "SNMP::Info::IPv6(3)"
name: "snmp-info-ipv6"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ipv6/"
description: "SNMP::Info::IPv6 – SNMP Interface for obtaining IPv6 addresses and IPv6 address mappings"
---

<p>SNMP::Info::IPv6 – SNMP Interface for obtaining IPv6 addresses and IPv6 address mappings</p> <h2>AUTHOR</h2>
<p>Jeroen van Ingen and Carlos Vicente</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $info = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $info-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>The SNMP::Info::IPv6 class implements functions for mapping IPv6 addresses to MAC addresses, interfaces and more. It will use data from the <i>IP-MIB</i>, <i>IPV6-MIB</i>, or the <i>CISCO-IETF-IP-MIB</i>, whichever is supported by the device.</p>
<p>This class is inherited by Info::Layer3 to provide IPv6 node tracking across device classes.</p>
<p>For debugging purposes you can call this class directly as you would SNMP::Info</p>

<pre> my $info = SNMP::Info::IPv6-&gt;new(...);
</pre> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>IP-MIB</i></dt> 
 
<dt><i>IPV6-MIB</i></dt> 
 
<dt><i>CISCO-IETF-IP-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>none.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Internet Address Table</h3>
<dl> 
<dt>$info-&gt;<b>ipv6_n2p_addr()</b></dt> 
 
<dt>$info-&gt;<b>ipv6_n2p_if()</b></dt> 
 
<dt>$info-&gt;<b>ipv6_n2p_mac()</b></dt> 
 
<dt>$info-&gt;<b>ipv6_n2p_state()</b></dt> 
 
<dt>$info-&gt;<b>ipv6_n2p_type()</b></dt> 
 
<dt>$info-&gt;<b>ipv6_index()</b></dt> 
<dd>Maps an IPv6 address to an interface &quot;ifIndex&quot;</dd> 
<dt>$info-&gt;<b>ipv6_type()</b></dt> 
<dd>Maps an IPv6 address to its type (unicast, anycast, etc.)</dd> 
<dt>$info-&gt;<b>ipv6_pfx_origin()</b></dt> 
<dd>Maps an IPv6 prefix with its origin (manual, well-known, dhcp, etc.)</dd> 
<dt>$info-&gt;<b>ipv6_addr_prefix()</b></dt> 
<dd>Maps IPv6 addresses with their prefixes</dd> 
<dt>$info-&gt;<b>ipv6_addr_prefixlength()</b></dt> 
<dd>Maps IPv6 addresses with their prefix length</dd> 
<dt>$info-&gt;<b>ipv6_addr()</b></dt> 
<dd>Maps a table instance to an IPv6 address</dd>
</dl> <h3>Internet Address Translation Table</h3>
<dl> 
<dt>$info-&gt;<b>c_inet_phys_address()</b></dt> 
<dd>Maps an address of type &quot;cInetNetToMediaNetAddressType&quot; on interface &quot;ifIndex&quot; to a physical address.</dd>
</dl> <h2>MUNGES</h2>
<dl> 
<dt><b>munge_physaddr()</b></dt> 
<dd>Takes an octet stream (HEX-STRING) and returns a colon separated ASCII hex string.</dd> 
<dt>parse_inetaddress</dt> 
<dd>Parses an InetAddress as defined by INET-ADDRESS-MIB. <p>Returns a hashref with the type as defined by InetAddressType, the textual address and optionally the zone_identifier.</p> </dd>
</dl>
