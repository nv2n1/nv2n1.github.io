---
title: "SNMP::Info::Layer3::Netscreen(3)"
name: "snmp-info-layer3-netscreen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-netscreen/"
description: "SNMP::Info::Layer3::Netscreen – SNMP Interface to Juniper Netscreen Devices"
---

<p>SNMP::Info::Layer3::Netscreen – SNMP Interface to Juniper Netscreen Devices</p> <h2>AUTHOR</h2>
<p>Kent Hamilton</p> <h2>SYNOPSIS</h2>
<pre><code>    #Let SNMP::Info determine the correct subclass for you.
    my $netscreen = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $netscreen-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Juniper Netscreen device through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::IEEE802dot11</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>NETSCREEN-SMI</i></dt> 
 
<dt><i>NETSCREEN-PRODUCTS-MIB</i></dt> 
 
<dt><i>NETSCREEN-INTERFACE-MIB</i></dt> 
 
<dt><i>NETSCREEN-SET-GEN-MIB</i></dt> 
 
<dt><i>NETSCREEN-IP-ARP-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::IEEE802dot11 for its MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$netscreen-&gt;<b>model()</b></dt> 
<dd>Tries to reference $netscreen-&gt;<b>id()</b> to <i>NETSCREEN-PRODUCTS-MIB</i></dd> 
<dt>$netscreen-&gt;<b>vendor()</b></dt> 
<dd>Returns 'juniper'</dd> 
<dt>$netscreen-&gt;<b>os()</b></dt> 
<dd>Returns 'screenos'</dd> 
<dt>$netscreen-&gt;<b>os_ver()</b></dt> 
<dd>Extracts the OS version from the description string.</dd> 
<dt>$netscreen-&gt;<b>serial()</b></dt> 
<dd>Returns serial number.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$netscreen-&gt;<b>layers()</b></dt> 
<dd>Returns 01001110. Device doesn't report layers properly, modified to reflect Layer 2 and 3 functionality.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Globals imported from SNMP::Info::IEEE802dot11</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::IEEE802dot11 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<p><i>Interface Information</i></p>
<dl> 
<dt>$netscreen-&gt;<b>interfaces()</b></dt> 
<dd>Creates a map between the interface identifier (iid) and the physical port name. <p>Defaults to &quot;insIfDescr&quot; if available, uses &quot;nsIfName&quot; if not.</p> </dd> 
<dt>$netscreen-&gt;<b>i_description()</b></dt> 
<dd>Description of the interface. Uses &quot;insIfDescr&quot; if available, &quot;nsIfName&quot; if not.</dd> 
<dt>$netscreen-&gt;<b>i_index()</b></dt> 
<dd>Default SNMP IID to Interface index. <p>(&quot;nsIfIndex&quot;)</p> </dd> 
<dt>$netscreen-&gt;<b>i_lastchange()</b></dt> 
<dd>The value of &quot;sysUpTime&quot; when this port last changed states (up,down), maps from &quot;ifIndex&quot; to &quot;nsIfIndex&quot;. <p>(&quot;ifLastChange&quot;)</p> </dd> 
<dt>$netscreen-&gt;<b>i_mac()</b></dt> 
<dd>MAC address of the interface. Note this is just the MAC of the port, not anything connected to it. Uses &quot;nsIfMAC&quot; if available, &quot;ifPhysAddress&quot; if not.</dd> 
<dt>$netscreen-&gt;<b>i_mtu()</b></dt> 
<dd>INTEGER. Interface MTU value, maps from &quot;ifIndex&quot; to &quot;nsIfIndex&quot;. <p>(&quot;ifMtu&quot;)</p> </dd> 
<dt>$netscreen-&gt;<b>i_name()</b></dt> 
<dd>Interface Name field. <p>(&quot;nsIfName&quot;)</p> </dd> 
<dt>$netscreen-&gt;<b>i_speed()</b></dt> 
<dd>Speed of the link, maps from &quot;ifIndex&quot; to &quot;nsIfIndex&quot;.</dd> 
<dt>$netscreen-&gt;<b>i_type()</b></dt> 
<dd>Interface type. Maps from &quot;ifIndex&quot; to &quot;nsIfIndex&quot;. <p>(&quot;ifType&quot;)</p> </dd> 
<dt>$netscreen-&gt;<b>i_up()</b></dt> 
<dd>Link Status of the interface. Typical values are 'up' and 'down'. <p>(&quot;nsIfStatus&quot;)</p> </dd> 
<dt>$netscreen-&gt;<b>i_up_admin()</b></dt> 
<dd>Administrative status of the port. Checks both &quot;ifAdminStatus&quot; and &quot;nsIfStatus&quot;.</dd>
</dl>
<p><i>IP Address Table</i></p>
<p>Each entry in this table is an IP address in use on this device.</p>
<dl> 
<dt>$netscreen-&gt;<b>ip_index()</b></dt> 
<dd>Maps the IP Table to the IID</dd> 
<dt>$netscreen-&gt;<b>ip_table()</b></dt> 
<dd>Maps the Table to the IP address <p>(&quot;nsIfIp&quot;)</p> </dd> 
<dt>$netscreen-&gt;<b>ip_netmask()</b></dt> 
<dd>Gives netmask setting for IP table entry. <p>(&quot;nsIfNetmask&quot;)</p> </dd>
</dl>
<p><i>Forwarding Table</i></p>
<p>Uses &quot;nsIpArpTable&quot; to emulate the forwarding table.</p>
<dl> 
<dt>$netscreen-&gt;<b>fw_index()</b></dt> 
<dd>Maps the Forwarding Table to the IID</dd> 
<dt>$netscreen-&gt;<b>fw_mac()</b></dt> 
<dd>Returns reference to hash of forwarding table MAC Addresses.</dd> 
<dt>$netscreen-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to hash of forwarding table entries port interface identifier (IID).</dd> 
<dt>$netscreen-&gt;<b>bp_index()</b></dt> 
<dd>Returns reference to hash of bridge port table entries map back to interface identifier (IID).</dd>
</dl> <h3>Arp Cache Table</h3>
<dl> 
<dt>$netscreen-&gt;<b>at_index()</b></dt> 
<dd>Returns reference to hash. Maps ARP table entries to Interface IIDs <p>If the device doesn't support &quot;ipNetToMediaIfIndex&quot;, this will try the proprietary &quot;nsIpArpIfIdx&quot;.</p> </dd> 
<dt>$netscreen-&gt;<b>at_paddr()</b></dt> 
<dd>Returns reference to hash. Maps ARP table entries to MAC addresses. <p>If the device doesn't support &quot;ipNetToMediaPhysAddress&quot;, this will try the proprietary &quot;nsIpArpMac&quot;.</p> </dd> 
<dt>$netscreen-&gt;<b>at_netaddr()</b></dt> 
<dd>Returns reference to hash. Maps ARP table entries to IP addresses. <p>If the device doesn't support &quot;ipNetToMediaNetAddress&quot;, this will try the proprietary &quot;nsIpArpIp&quot;.</p> </dd>
</dl>
<p><i>Wireless Information</i></p>
<dl> 
<dt>$dot11-&gt;<b>i_ssidlist()</b></dt> 
<dd>Returns reference to hash. SSID's recognized by the radio interface. Remaps from &quot;ifIndex&quot; to &quot;nsIfIndex&quot;. <p>(&quot;dot11DesiredSSID&quot;)</p> </dd> 
<dt>$dot11-&gt;<b>i_80211channel()</b></dt> 
<dd>Returns reference to hash. Current operating frequency channel of the radio interface. Remaps from &quot;ifIndex&quot; to &quot;nsIfIndex&quot;.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot11</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::IEEE802dot11 for details.</p>
