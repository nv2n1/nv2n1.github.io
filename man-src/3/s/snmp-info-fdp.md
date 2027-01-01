---
title: "SNMP::Info::FDP(3)"
name: "snmp-info-fdp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-fdp/"
description: "SNMP::Info::FDP – SNMP Interface to Foundry Discovery Protocol (FDP) using SNMP"
---

<p>SNMP::Info::FDP – SNMP Interface to Foundry Discovery Protocol (FDP) using SNMP</p> <h2>AUTHOR</h2>
<p>Bruce Rodger, Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> my $fdp = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'router',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                           );
 my $class = $fdp-&gt;class();
 print " Using device sub class : $class\n";
 $hasfdp   = $fdp-&gt;hasFDP() ? 'yes' : 'no';
 # Print out a map of device ports with FDP neighbors:
 my $interfaces   = $fdp-&gt;interfaces();
 my $fdp_if       = $fdp-&gt;fdp_if();
 my $fdp_ip       = $fdp-&gt;fdp_ip();
 my $fdp_port     = $fdp-&gt;fdp_port();
 foreach my $fdp_key (keys %$fdp_ip){
    my $iid           = $fdp_if-&gt;{$fdp_key};
    my $port          = $interfaces-&gt;{$iid};
    my $neighbor      = $fdp_ip-&gt;{$fdp_key};
    my $neighbor_port = $fdp_port-&gt;{$fdp_key};
    print "Port : $port connected to $neighbor / $neighbor_port\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::FDP is a subclass of SNMP::Info that provides an object oriented interface to FDP information through SNMP.</p>
<p>FDP is a Layer 2 protocol that supplies topology information of devices that also speak FDP, mostly switches and routers. It has similar functionality to Cisco's CDP, and the SNMP interface is virtually identical. FDP is implemented in Brocade (Foundry) devices.</p>
<p>Create or use a device subclass that inherits this class. Do not use directly.</p>
<p>Each device implements a subset of the global and cache entries. Check the return value to see if that data is held by the device.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>FOUNDRY-SN-SWITCH-GROUP-MIB</i></dt> 
<dd>Needs a reasonably recent MIB. Works OK with B2R07604A.mib, but doesn't work with B2R07600C.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$fdp-&gt;<b>hasFDP()</b></dt> 
<dd>Is FDP is active in this device? <p>Accounts for SNMP version 1 devices which may have FDP but not <b>fdp_run()</b></p> </dd> 
<dt>$fdp-&gt;<b>fdp_run()</b></dt> 
<dd>Is FDP enabled on this device? <p>(&quot;fdpGlobalRun&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_interval()</b></dt> 
<dd>Interval in seconds at which FDP messages are generated. <p>(&quot;fdpGlobalMessageInterval&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_holdtime()</b></dt> 
<dd>Time in seconds that FDP messages are kept. <p>(&quot;fdpGlobalHoldTime&quot;)</p> </dd>
</dl> <h3>Overrides</h3>
<p>CDP compatibility</p>
<dl> 
<dt>$fdp-&gt;<b>fdp_interval()</b></dt> 
<dd>Interval in seconds at which FDP messages are generated. <p>(&quot;fdpGlobalMessageInterval&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_holdtime()</b></dt> 
<dd>Time in seconds that FDP messages are kept. <p>(&quot;fdpGlobalHoldTime&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_id()</b></dt> 
<dd>Returns FDP device ID. <p>This is the device id broadcast via FDP to other devices, and is what is retrieved from remote devices with $fdp-&gt;<b>id()</b>.</p> <p>(&quot;fdpGlobalDeviceId&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_run()</b></dt> 
<dd>Is FDP enabled on this device?</dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<p>CDP compatibility</p>
<dl> 
<dt>$fdp-&gt;<b>fdp_capabilities()</b></dt> 
<dd>Returns Device Functional Capabilities. Results are munged into an ascii binary string, MSB. Each digit represents a bit from the table below. <p>From &lt;http://www.cisco.com/univercd/cc/td/doc/product/lan/trsrb/frames.htm#18843&gt;:</p> <p>(Bit) - Description</p> </dd>
</dl> <dl> 
<dt>(0x40) - Provides level 1 functionality.</dt> 
 
<dt>(0x20) - The bridge or switch does not forward IGMP Report packets on non router ports.</dt> 
 
<dt>(0x10) - Sends and receives packets for at least one network layer protocol. If the device is routing the protocol, this bit should not be set.</dt> 
 
<dt>(0x08) - Performs level 2 switching. The difference between this bit and bit 0x02 is that a switch does not run the Spanning-Tree Protocol. This device is assumed to be deployed in a physical loop-free topology.</dt> 
 
<dt>(0x04) - Performs level 2 source-route bridging. A source-route bridge would set both this bit and bit 0x02.</dt> 
 
<dt>(0x02) - Performs level 2 transparent bridging.</dt> 
 
<dt>(0x01) - Performs level 3 routing for at least one network layer protocol.</dt> 

</dl> <p>Thanks to Martin Lorensen for a pointer to this information.</p>
<p>(&quot;fdpCacheCapabilities&quot;)</p> <dl> 
<dt>$fdp-&gt;<b>fdp_id()</b></dt> 
<dd>Returns remote device id string <p>(&quot;fdpCacheDeviceId&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table. <p>In order to map the fdp table entry back to the <b>interfaces()</b> entry, we truncate the last number off of it :</p>  <pre>  my $fdp_ip       = $device-&gt;fdp_ip();
  my %fdp_if
  foreach my $key (keys %$fdp_ip){
      $iid = $key;
      ## Truncate off .1 from fdp response
      $iid =~ s/\.\d+$//;
      $fdp_if{$key} = $iid;
  }
  return \%fdp_if;
    </pre> </dd> 
<dt>$fdp-&gt;<b>fdp_ip()</b></dt> 
<dd>Returns remote IP address <p>(&quot;fdpCacheAddress&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_platform()</b></dt> 
<dd>Returns remote platform id <p>(&quot;fdpCachePlatform&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_port()</b></dt> 
<dd>Returns remote port ID <p>(&quot;fdpDevicePort&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_proto()</b></dt> 
<dd>Returns remote address type received. Usually IP. <p>(&quot;fdpCacheAddressType&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_ver()</b></dt> 
<dd>Returns remote hardware version <p>(&quot;fdpCacheVersion&quot;)</p> </dd> 
<dt>$fdp-&gt;<b>fdp_cache_type()</b></dt> 
<dd>Returns type of entry received, either FDP or CDP. <p>(&quot;snFdpCacheVendorId&quot;)</p> </dd>
</dl>
