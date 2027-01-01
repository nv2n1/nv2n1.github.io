---
title: "SNMP::Info::Layer1::S3000(3)"
name: "snmp-info-layer1-s3000"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer1-s3000/"
description: "SNMP::Info::Layer1::S3000 – SNMP Interface to Synoptics / Nortel Hubs"
---

<p>SNMP::Info::Layer1::S3000 – SNMP Interface to Synoptics / Nortel Hubs</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    #Let SNMP::Info determine the correct subclass for you.
    my $s3000 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $s3000-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Bay hub device through SNMP. Also provides device MAC to port mapping through the proprietary MIB.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>SYNOPTICS-COMMON-MIB</i></dt> 
 
<dt><i>SYNOPTICS-ETHERNET-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$s3000-&gt;<b>vendor()</b></dt> 
<dd>Returns 'nortel'</dd> 
<dt>$s3000-&gt;<b>os()</b></dt> 
<dd>Returns 'synoptics'</dd> 
<dt>$s3000-&gt;<b>model()</b></dt> 
<dd>Cross references $s3000-&gt;<b>id()</b> to the <i>SYNOPTICS-MIB</i> and returns the results. <p>Removes &quot;sreg-&quot; from the model name and returns only the numeric model identifier.</p> </dd> 
<dt>$stack-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version specified as major.minor.maint. <p>(&quot;s3AgentSwMajorVer&quot;).(&quot;s3AgentSwMinorVer&quot;).(&quot;s3AgentSwMaintVer&quot;)</p> </dd> 
<dt>$stack-&gt;<b>os_bin()</b></dt> 
<dd>Returns the firmware version. (&quot;s3AgentFwVer&quot;)</dd> 
<dt>$s3000-&gt;<b>mac()</b></dt> 
<dd>Returns MAC of the advertised IP address of the device.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$s3000-&gt;<b>layers()</b></dt> 
<dd>Returns 00000011. Class emulates Layer 2 functionality through proprietary MIBs.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$s3000-&gt;<b>i_index()</b></dt> 
<dd>Returns reference to map of IIDs to Interface index. <p>Since hubs do not support &quot;ifIndex&quot;, the interface index is created using the formula (board * 256 + port). This is required to support devices with more than one module.</p> </dd> 
<dt>$s3000-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to physical ports.</dd> 
<dt>$s3000-&gt;<b>i_duplex()</b></dt> 
<dd>Returns half, hubs do not support full duplex.</dd> 
<dt>$s3000-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns half, hubs do not support full duplex.</dd> 
<dt>$s3000-&gt;<b>i_speed()</b></dt> 
<dd>Returns 10000000. The hubs only support 10 Mbs Ethernet.</dd> 
<dt>$s3000-&gt;<b>i_up()</b></dt> 
<dd>Returns (&quot;s3EnetPortLinkStatus&quot;) for each port. Translates on/off to up/down.</dd> 
<dt>$s3000-&gt;<b>i_up_admin()</b></dt> 
<dd>Returns (&quot;s3EnetPortPartStatus&quot;) for each port.</dd> 
<dt>$s3000-&gt;set_i_up_admin(state, ifIndex)</dt> 
<dd>Sets port state, must be supplied with state and port &quot;ifIndex&quot; <p>State choices are 'up' or 'down'</p> <p>Example: <br/> my %if_map = reverse %{$s3000-&gt;<b>interfaces()</b>}; <br/> $s3000-&gt;set_i_up_admin('down', $if_map{'1.1'}) <br/> or die &quot;Couldn't change port state. &quot;,$s3000-&gt;<b>error</b>(1);</p> </dd> 
<dt>$s3000-&gt;<b>bp_index()</b></dt> 
<dd>Simulates bridge MIB by returning reference to a hash containing the index for both the keys and values.</dd> 
<dt>$s3000-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to map of IIDs of the &quot;SYNOPTICS-ETHERNET-MIB::s3EnetShowNodesTable&quot; to the Interface index.</dd> 
<dt>$s3000-&gt;<b>fw_mac()</b></dt> 
<dd>(&quot;s3EnetShowNodesMacAddress&quot;)</dd> 
<dt>$s3000-&gt;<b>s3000_topo_port()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value:Port Number (interface iid) <p>(&quot;s3EnetTopNmmPort&quot;)</p> </dd> 
<dt>$s3000-&gt;<b>s3000_topo_mac()</b></dt> 
<dd>(&quot;s3EnetTopNmmMacAddr&quot;) <p>Returns reference to hash. Key: Table entry, Value:Remote MAC address</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
