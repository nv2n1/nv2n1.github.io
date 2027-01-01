---
title: "SNMP::Info::Layer1(3)"
name: "snmp-info-layer1"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer1/"
description: "SNMP::Info::Layer1 – SNMP Interface to network devices serving Layer1 only."
---

<p>SNMP::Info::Layer1 – SNMP Interface to network devices serving Layer1 only.</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $l1 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $l1-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";
 # Let's get some basic Port information
 my $interfaces = $l1-&gt;interfaces();
 my $i_up       = $l1-&gt;i_up();
 my $i_speed    = $l1-&gt;i_speed();
 foreach my $iid (keys %$interfaces) {
    my $port  = $interfaces-&gt;{$iid};
    my $up    = $i_up-&gt;{$iid};
    my $speed = $i_speed-&gt;{$iid}
    print "Port $port is $up. Port runs at $speed.\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class is usually used as a superclass for more specific device classes listed under SNMP::Info::Layer1::* Please read all docs under SNMP::Info first.</p>
<p>Provides abstraction to the configuration information obtainable from a Layer1 device through SNMP. Information is stored in a number of MIBs.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $l1 = new SNMP::Info::Layer1(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>SNMP-REPEATER-MIB</i></dt> 

</dl>
<p>MIBs required for &quot;REQUIREMENTS&quot; in SNMP::Info</p>
<p>See &quot;REQUIREMENTS&quot; in SNMP::Info for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$l1-&gt;<b>ports_managed()</b></dt> 
<dd>Gets the number of ports under the interface mib <p>(&quot;ifNumber&quot;)</p> </dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$l1-&gt;<b>model()</b></dt> 
<dd>Cross references $l1-&gt;<b>id()</b> with product IDs. <p>For HP devices, removes 'hpswitch' from the name</p> <p>For Cisco devices, removes 'sysid' from the name</p> </dd> 
<dt>$l1-&gt;<b>vendor()</b></dt> 
<dd>Tries to discover the vendor from $l1-&gt;<b>model()</b> and $l1-&gt;<b>vendor()</b></dd> 
<dt>$l1-&gt;<b>ports()</b></dt> 
<dd>Adds the values from <b>rptr_ports()</b> and <b>ports_managed()</b></dd> 
<dt>$l1-&gt;<b>slots()</b></dt> 
<dd>Number of 'groups' in the Repeater MIB <p>(&quot;rptrGroupCapacity&quot;)</p> </dd>
</dl> <h3>Global Methods imported from SNMP::Info</h3>
<p>See documentation in &quot;USAGE&quot; in SNMP::Info for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$l1-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port.</dd> 
<dt>$l1-&gt;<b>i_up()</b></dt> 
<dd>Returns reference to map of IIDs to link status.</dd> 
<dt>$l1-&gt;<b>i_up_admin()</b></dt> 
<dd>Returns reference to map of IIDs to administrative link status.</dd>
</dl> <h3>Repeater MIB</h3>
<dl> 
<dt>$l1-&gt;<b>rptr_ports()</b></dt> 
<dd>Number of ports in each group. <p>(&quot;rptrGroupPortCapacity&quot;)</p> </dd> 
<dt>$l1-&gt;<b>rptr_port()</b></dt> 
<dd>Port number in Group <p>(&quot;rptrPortIndex&quot;)</p> </dd> 
<dt>$l1-&gt;<b>rptr_slot()</b></dt> 
<dd>Group (slot) Number for given port. <p>(&quot;rptrPortGroupIndex&quot;)</p> </dd> 
<dt>$l1-&gt;<b>rptr_up_admin()</b></dt> 
<dd>(&quot;rptrPortAdminStatus&quot;)</dd> 
<dt>$l1-&gt;<b>rptr_up()</b></dt> 
<dd>(&quot;rptrPortOperStatus&quot;)</dd> 
<dt>$l1-&gt;<b>rptr_last_src()</b></dt> 
<dd>(&quot;rptrAddrTrackNewLastSrcAddress&quot;)</dd>
</dl> <h3>Table Methods imported from SNMP::Info</h3>
<p>See documentation in &quot;USAGE&quot; in SNMP::Info for details.</p>
