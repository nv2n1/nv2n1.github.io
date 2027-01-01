---
title: "SNMP::Info::SONMP(3)"
name: "snmp-info-sonmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-sonmp/"
description: "SNMP::Info::SONMP – SNMP Interface to SynOptics Network Management Protocol (SONMP)"
---

<p>SNMP::Info::SONMP – SNMP Interface to SynOptics Network Management Protocol (SONMP)</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> my $sonmp = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'router',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                           );
 my $class = $sonmp-&gt;class();
 print " Using device sub class : $class\n";
 $hassonmp   = $sonmp-&gt;hasSONMP() ? 'yes' : 'no';
 # Print out a map of device ports with SONMP neighbors:
 my $interfaces     = $sonmp-&gt;interfaces();
 my $sonmp_if       = $sonmp-&gt;sonmp_if();
 my $sonmp_ip       = $sonmp-&gt;sonmp_ip();
 my $sonmp_port     = $sonmp-&gt;sonmp_port();
 foreach my $sonmp_key (keys %$sonmp_ip){
    my $iid           = $sonmp_if-&gt;{$sonmp_key};
    my $port          = $interfaces-&gt;{$iid};
    my $neighbor      = $sonmp_ip-&gt;{$sonmp_key};
    my $neighbor_port = $sonmp_port-&gt;{$sonmp_key};
    print "Port : $port connected to $neighbor / $neighbor_port\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::SONMP is a subclass of SNMP::Info that provides an object oriented interface to the SynOptics Network Management Protocol (SONMP) information through SNMP.</p>
<p>SONMP is a Layer 2 protocol that supplies topology information of devices that also speak SONMP, mostly switches and hubs. SONMP is implemented in SynOptics, Bay, Nortel, and Avaya devices. SONMP has been rebranded by Bay then Nortel and may be referred to by several different names, including Nortel Discovery Protocol (NDP).</p>
<p>Create or use a device subclass that inherits this class. Do not use directly.</p>
<p>Each device implements a subset of the global and cache entries. Check the return value to see if that data is held by the device.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>SYNOPTICS-ROOT-MIB</i></dt> 
 
<dt><i>S5-ETH-MULTISEG-TOPOLOGY-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$sonmp-&gt;<b>index_factor()</b></dt> 
<dd>Returns a number representing the number of ports reserved per slot or switch within the device MIB. Defaults to 32.</dd> 
<dt>$sonmp-&gt;<b>slot_offset()</b></dt> 
<dd>Returns the offset if slot numbering does not start at 0. Defaults to 1.</dd> 
<dt>$sonmp-&gt;<b>port_offset()</b></dt> 
<dd>Returns the offset if port numbering does not start at 0. Defaults to 0.</dd> 
<dt>$sonmp-&gt;<b>hasSONMP()</b></dt> 
<dd>Is SONMP is active in this device?</dd> 
<dt>$sonmp-&gt;<b>sonmp_gid()</b></dt> 
<dd>Returns the IP that the device is sending out for its Nmm topology info. <p>(&quot;s5EnMsTopIpAddr&quot;)</p> </dd> 
<dt>$sonmp-&gt;<b>sonmp_run()</b></dt> 
<dd>Returns true if SONMP is on for this device. <p>(&quot;s5EnMsTopStatus&quot;)</p> </dd> 
<dt>$sonmp-&gt;<b>mac()</b></dt> 
<dd>Returns MAC of the advertised IP address of this device.</dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Layer2 Topology info (&quot;s5EnMsTopNmmTable&quot;)</h3>
<dl> 
<dt>$sonmp-&gt;<b>sonmp_topo_slot()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value:slot number <p>(&quot;s5EnMsTopNmmSlot&quot;)</p> </dd> 
<dt>$sonmp-&gt;<b>sonmp_topo_port()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value:Port Number (interface iid) <p>(&quot;s5EnMsTopNmmPort&quot;)</p> </dd> 
<dt>$sonmp-&gt;<b>sonmp_topo_ip()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value:Remote IP address of entry <p>(&quot;s5EnMsTopNmmIpAddr&quot;)</p> </dd> 
<dt>$sonmp-&gt;<b>sonmp_topo_seg()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value:Remote Segment ID <p>(&quot;s5EnMsTopNmmSegId&quot;)</p> </dd> 
<dt>$sonmp-&gt;<b>sonmp_topo_mac()</b></dt> 
<dd>(&quot;s5EnMsTopNmmMacAddr&quot;) <p>Returns reference to hash. Key: Table entry, Value:Remote MAC address</p> </dd> 
<dt>$sonmp-&gt;sonmp_topo_platform</dt> 
<dd>Returns reference to hash. Key: Table entry, Value:Remote Device Type <p>(&quot;s5EnMsTopNmmChassisType&quot;)</p> </dd> 
<dt>$sonmp-&gt;sonmp_topo_localseg</dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Boolean, if <b>bay_topo_seg()</b> is local. <p>(&quot;s5EnMsTopNmmLocalSeg&quot;)</p> </dd>
</dl> <h3>Layer2 Topology info (&quot;s5EnMsTopNmmEnhancedTable&quot;)</h3>
<dl> 
<dt>$sonmp-&gt;<b>sonmp_topo_e_mac()</b></dt> 
<dd>(&quot;s5EnMsTopNmmEnhancedMacAddr&quot;) <p>Returns reference to hash. Key: Table entry, Value:Remote MAC address</p> </dd> 
<dt>$sonmp-&gt;sonmp_topo_e_platform</dt> 
<dd>Returns reference to hash. Key: Table entry, Value:Remote Device Type <p>(&quot;s5EnMsTopNmmEnhancedChassisType&quot;)</p> </dd>
</dl> <h3>Common topology information</h3>
<p>All entries with port=0 are local and ignored.</p>
<dl> 
<dt>$sonmp-&gt;<b>sonmp_if()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Local port (interfaces)</dd> 
<dt>$sonmp-&gt;<b>sonmp_ip()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Remote IP address <p>If multiple entries exist with the same local port, <b>sonmp_if()</b>, with different IPv4 addresses, <b>sonmp_ip()</b>, there is either a non SONMP device in between two or more devices or multiple devices which are not directly connected.</p> <p>Use the data from the Layer2 Topology Table below to dig deeper.</p> </dd> 
<dt>$sonmp-&gt;<b>sonmp_port()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Remote port (interfaces)</dd> 
<dt>$sonmp-&gt;<b>sonmp_platform()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Remote device type</dd>
</dl>
