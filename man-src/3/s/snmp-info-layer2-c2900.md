---
title: "SNMP::Info::Layer2::C2900(3)"
name: "snmp-info-layer2-c2900"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-c2900/"
description: "SNMP::Info::Layer2::C2900 – SNMP Interface to Cisco Catalyst 2900 Switches running IOS"
---

<p>SNMP::Info::Layer2::C2900 – SNMP Interface to Cisco Catalyst 2900 Switches running IOS</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $c2900 = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $c2900-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a C2900 device through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2::Cisco</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-C2900-MIB</i></dt> 
<dd>Part of the v2 MIBs from Cisco.</dd>
</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2::Cisco for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$c2900-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'</dd> 
<dt>$c2900-&gt;<b>cisco_comm_indexing()</b></dt> 
<dd>Returns 1. Use vlan indexing.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2::Cisco</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2::Cisco for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$c2900-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port. <p>On the 2900 devices i_name isn't reliable, so we override to just the description.</p> <p>Next all dots are changed for forward slashes so that the physical port name is the same as the broad-casted CDP port name. <br/> (Ethernet0.1 -&gt; Ethernet0/1)</p> <p>Also, any weird characters are removed, as I saw a few pop up.</p> </dd> 
<dt>$c2900-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex <p>Crosses $c2900-&gt;<b>c2900_p_index()</b> with $c2900-&gt;<b>c2900_p_duplex()</b></p> </dd> 
<dt>$c2900-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting <p>Crosses $c2900-&gt;<b>c2900_p_index()</b> with $c2900-&gt;<b>c2900_p_duplex_admin()</b></p> </dd> 
<dt>$c2900-&gt;<b>i_speed_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin speed setting.</dd>
</dl> <h3><i>C2900-MIB</i> Port Entry Table</h3>
<dl> 
<dt>$c2900-&gt;<b>c2900_p_index()</b></dt> 
<dd>Maps the Switch Port Table to the IID <p>(&quot;c2900PortIfIndex&quot;)</p> </dd> 
<dt>$c2900-&gt;<b>c2900_p_duplex()</b></dt> 
<dd>Gives Port Duplex Info <p>(&quot;c2900PortDuplexStatus&quot;)</p> </dd> 
<dt>$c2900-&gt;<b>c2900_p_duplex_admin()</b></dt> 
<dd>Gives admin setting for Duplex Info <p>(&quot;c2900PortDuplexState&quot;)</p> </dd> 
<dt>$c2900-&gt;<b>c2900_p_speed_admin()</b></dt> 
<dd>Gives Admin speed of port <p>(&quot;c2900PortAdminSpeed&quot;)</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2::Cisco</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2::Cisco for details.</p> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$c2900-&gt;set_i_speed_admin(speed, ifIndex)</dt> 
<dd>Sets port speed, must be supplied with speed and port &quot;ifIndex&quot; <p>Speed choices are 'auto', '10', '100'</p> <p>Crosses $c2900-&gt;<b>c2900_p_index()</b> with $c2900-&gt;<b>c2900_p_speed_admin()</b> to utilize port &quot;ifIndex&quot;.</p>  <pre>    Example:
    my %if_map = reverse %{$c2900-&gt;interfaces()};
    $c2900-&gt;set_i_speed_admin('auto', $if_map{'FastEthernet0/1'})
        or die &quot;Couldn't change port speed. &quot;,$c2900-&gt;error(1);
    </pre> </dd> 
<dt>$c2900-&gt;set_i_duplex_admin(duplex, ifIndex)</dt> 
<dd>Sets port duplex, must be supplied with duplex and port &quot;ifIndex&quot; <p>Speed choices are 'auto', 'half', 'full'</p> <p>Crosses $c2900-&gt;<b>c2900_p_index()</b> with $c2900-&gt;<b>c2900_p_duplex_admin()</b> to utilize port &quot;ifIndex&quot;.</p>  <pre>    Example:
    my %if_map = reverse %{$c2900-&gt;interfaces()};
    $c2900-&gt;set_i_duplex_admin('auto', $if_map{'FastEthernet0/1'})
        or die &quot;Couldn't change port duplex. &quot;,$c2900-&gt;error(1);
    </pre> </dd>
</dl>
