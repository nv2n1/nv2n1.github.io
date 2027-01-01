---
title: "SNMP::Info::CDP(3)"
name: "snmp-info-cdp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-cdp/"
description: "SNMP::Info::CDP – SNMP Interface to Cisco Discovery Protocol (CDP) using SNMP"
---

<p>SNMP::Info::CDP – SNMP Interface to Cisco Discovery Protocol (CDP) using SNMP</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> my $cdp = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'router',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                           );
 my $class = $cdp-&gt;class();
 print " Using device sub class : $class\n";
 $hascdp   = $cdp-&gt;hasCDP() ? 'yes' : 'no';
 # Print out a map of device ports with CDP neighbors:
 my $interfaces   = $cdp-&gt;interfaces();
 my $cdp_if       = $cdp-&gt;cdp_if();
 my $cdp_ip       = $cdp-&gt;cdp_ip();
 my $cdp_port     = $cdp-&gt;cdp_port();
 foreach my $cdp_key (keys %$cdp_ip){
    my $iid           = $cdp_if-&gt;{$cdp_key};
    my $port          = $interfaces-&gt;{$iid};
    my $neighbor      = $cdp_ip-&gt;{$cdp_key};
    my $neighbor_port = $cdp_port-&gt;{$cdp_key};
    print "Port : $port connected to $neighbor / $neighbor_port\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::CDP is a subclass of SNMP::Info that provides an object oriented interface to CDP information through SNMP.</p>
<p>CDP is a Layer 2 protocol that supplies topology information of devices that also speak CDP, mostly switches and routers. CDP is implemented by Cisco and several other vendors.</p>
<p>Create or use a device subclass that inherits this class. Do not use directly.</p>
<p>Each device implements a subset of the global and cache entries. Check the return value to see if that data is held by the device.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-CDP-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$cdp-&gt;<b>hasCDP()</b></dt> 
<dd>Is CDP is active in this device? <p>Accounts for SNMP version 1 devices which may have CDP but not <b>cdp_run()</b></p> </dd> 
<dt>$cdp-&gt;<b>cdp_run()</b></dt> 
<dd>Is CDP enabled on this device? Note that a lot of Cisco devices that implement CDP don't implement this value. @#%$! <p>(&quot;cdpGlobalRun&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_interval()</b></dt> 
<dd>Interval in seconds at which CDP messages are generated. <p>(&quot;cdpGlobalMessageInterval&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_holdtime()</b></dt> 
<dd>Time in seconds that CDP messages are kept. <p>(&quot;cdpGlobalHoldTime&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_gid()</b></dt> 
<dd>Returns CDP device ID. <p>This is the device id broadcast via CDP to other devices, and is what is retrieved from remote devices with $cdp-&gt;<b>id()</b>.</p> <p>(&quot;cdpGlobalDeviceId&quot;)</p> </dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>CDP CACHE ENTRIES</h3>
<dl> 
<dt>$cdp-&gt;<b>cdp_capabilities()</b></dt> 
<dd>Returns Device Functional Capabilities. Results are munged into an ascii binary string, MSB. Each digit represents a bit from the table below from the CDP Capabilities Mapping to Smartport Type table within the Cisco Small Business 200 Series Smart Switch Administration Guide, &lt;http://www.cisco.com/c/en/us/support/switches/small-business-200-series-smart-switches/products-maintenance-guides-list.html&gt;: <p>(Bit) - Description</p> </dd>
</dl> <dl> 
<dt>(0x400) - Two-Port MAC Relay.</dt> 
 
<dt>(0x200) - CAST Phone Port / CVTA / Supports-STP-Dispute depending upon platform.</dt> 
 
<dt>(0x100) - Remotely-Managed Device.</dt> 
 
<dt>(0x80) - VoIP Phone.</dt> 
 
<dt>(0x40) - Provides level 1 functionality.</dt> 
 
<dt>(0x20) - The bridge or switch does not forward IGMP Report packets on non router ports.</dt> 
 
<dt>(0x10) - Sends and receives packets for at least one network layer protocol. If the device is routing the protocol, this bit should not be set.</dt> 
 
<dt>(0x08) - Performs level 2 switching. The difference between this bit and bit 0x02 is that a switch does not run the Spanning-Tree Protocol. This device is assumed to be deployed in a physical loop-free topology.</dt> 
 
<dt>(0x04) - Performs level 2 source-route bridging. A source-route bridge would set both this bit and bit 0x02.</dt> 
 
<dt>(0x02) - Performs level 2 transparent bridging.</dt> 
 
<dt>(0x01) - Performs level 3 routing for at least one network layer protocol.</dt> 

</dl> <p>Thanks to Martin Lorensen for a pointer to the original information and CPAN user Alex for updates.</p>
<p>(&quot;cdpCacheCapabilities&quot;)</p> <dl> 
<dt>$cdp-&gt;<b>cdp_domain()</b></dt> 
<dd>Returns remote VTP Management Domain as defined in &quot;CISCO-VTP-MIB::managementDomainName&quot; <p>(&quot;cdpCacheVTPMgmtDomain&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_duplex()</b></dt> 
<dd>Returns the port duplex status from remote devices. <p>(&quot;cdpCacheDuplex&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_id()</b></dt> 
<dd>Returns remote device id string <p>(&quot;cdpCacheDeviceId&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table. <p>Note that a lot devices don't implement $cdp-&gt;<b>cdp_index()</b>, So if it isn't around, we fake it.</p> <p>In order to map the cdp table entry back to the <b>interfaces()</b> entry, we truncate the last number off of it :</p>  <pre>  # it exists, yay.
  my $cdp_index     = $device-&gt;cdp_index();
  return $cdp_index if defined $cdp_index;
  # if not, let's fake it
  my $cdp_ip       = $device-&gt;cdp_ip();
  my %cdp_if
  foreach my $key (keys %$cdp_ip){
      $iid = $key;
      ## Truncate off .1 from cdp response
      $iid =~ s/\.\d+$//;
      $cdp_if{$key} = $iid;
  }
  return \%cdp_if;
    </pre> </dd> 
<dt>$cdp-&gt;<b>cdp_index()</b></dt> 
<dd>Returns the mapping to the SNMP2 Interface table for CDP Cache Entries. <p>Most devices don't implement this, so you probably want to use $cdp-&gt;<b>cdp_if()</b> instead.</p> <p>See <b>cdp_if()</b> entry.</p> <p>(&quot;cdpCacheIfIndex&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_ip()</b></dt> 
<dd>If $cdp-&gt;<b>cdp_proto()</b> is supported, returns remote IPV4 address only. Otherwise it will return all addresses. <p>(&quot;cdpCacheAddress&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_addr()</b></dt> 
<dd>Returns remote address <p>(&quot;cdpCacheAddress&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_platform()</b></dt> 
<dd>Returns remote platform id <p>(&quot;cdpCachePlatform&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_port()</b></dt> 
<dd>Returns remote Port-ID. Most of the time this is a string with the port name, but this is not guaranteed to be so. <p>(&quot;cdpCacheDevicePort&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_proto()</b></dt> 
<dd>Returns remote address type received. Usually IP. <p>(&quot;cdpCacheAddressType&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_ver()</b></dt> 
<dd>Returns remote hardware version <p>(&quot;cdpCacheVersion&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_vlan()</b></dt> 
<dd>Returns the remote interface native VLAN. <p>(&quot;cdpCacheNativeVLAN&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_power()</b></dt> 
<dd>Returns the amount of power consumed by remote device in milliwatts munged for decimal placement. <p>(&quot;cdpCachePowerConsumption&quot;)</p> </dd> 
<dt>$cdp-&gt;<b>cdp_cap()</b></dt> 
<dd>Returns hash of arrays with each array containing the system capabilities supported by the remote system. Possible elements in the array are &quot;Router&quot;, &quot;Trans-Bridge&quot;, &quot;Source-Route-Bridge&quot;, &quot;Switch&quot;, &quot;Host&quot;, &quot;IGMP&quot;, &quot;Repeater&quot;, &quot;VoIP-Phone&quot;, &quot;Remotely-Managed-Device&quot;, &quot;Supports-STP-Dispute&quot;, and &quot;Two-port Mac Relay&quot;.</dd>
</dl> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$cdp-&gt;<b>munge_power()</b></dt> 
<dd>Inserts a decimal at the proper location.</dd>
</dl>
