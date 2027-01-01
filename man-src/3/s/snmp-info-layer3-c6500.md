---
title: "SNMP::Info::Layer3::C6500(3)"
name: "snmp-info-layer3-c6500"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-c6500/"
description: "SNMP::Info::Layer3::C6500 – SNMP Interface to Cisco Catalyst 6500 Layer 2/3 Switches running IOS and/or CatOS. Also Cisco Catalyst 2960, 2970, 3750 and 3850 series and blade switch CBS30x0 and CBS31x0 series running IOS."
---

<p>SNMP::Info::Layer3::C6500 – SNMP Interface to Cisco Catalyst 6500 Layer 2/3 Switches running IOS and/or CatOS. Also Cisco Catalyst 2960, 2970, 3750 and 3850 series and blade switch CBS30x0 and CBS31x0 series running IOS.</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $c6500 = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $c6500-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for Cisco Catalyst 6500 Layer 2/3 Switches.</p>
<p>These devices run IOS but have some of the same characteristics as the Catalyst WS-C family (5xxx). For example, forwarding tables are held in VLANs, and extended interface information is gleaned from <i>CISCO-SWITCH-MIB</i>.</p>
<p>It also supports the following IOS only series switches: Cisco Catalyst 2960, 2970, 3750 and 3850 series. Also blade switches from the CBS30x0 and CBS31x0 series.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::CiscoStack</dt> 
 
<dt>SNMP::Info::Layer3::CiscoSwitch</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-VIRTUAL-SWITCH-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStack for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3::CiscoSwitch for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::MAU for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$c6500-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'</dd> 
<dt>$c6500-&gt;<b>cvsSwitchMode()</b></dt> 
<dd>Returns the Switch status: multiNode or standalone.</dd> 
<dt>$c6500-&gt;<b>is_virtual_switch()</b></dt> 
<dd>Return 1 if the switch (&quot;cvsSwitchMode&quot;) is in multimode (VSS).</dd> 
<dt>$c6500-&gt;<b>serial()</b></dt> 
<dd>Returns serial number of unit (falls back to &quot;entPhysicalSerialNum&quot;).</dd>
</dl> <h3>Globals imported from SNMP::Info::CiscoStack</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoStack for details.</p> <h3>Globals imported from SNMP::Info::Layer3::CiscoSwitch</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3::CiscoSwitch for details.</p> <h3>Globals imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$c6500-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash of iid to current link duplex setting. <p>Newer software versions return duplex based upon the result of $c6500-&gt;<b>el_duplex()</b>. Otherwise it uses the result of the call to <b>CiscoStack::i_duplex()</b>.</p> <p>See SNMP::Info::EtherLike for <b>el_duplex()</b> method and SNMP::Info::CiscoStack for its <b>i_duplex()</b> method.</p> </dd> 
<dt>$c6500-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of iid to administrative duplex setting. <p>Newer software versions return duplex based upon the result of $c6500-&gt;<b>p_duplex()</b>. Otherwise it uses the result of the call to <b>CiscoStack::i_duplex()</b>.</p> <p>See SNMP::Info::CiscoStack for its <b>i_duplex()</b> and <b>p_duplex()</b> methods.</p> </dd> 
<dt>$c6500-&gt;set_i_duplex_admin(duplex, ifIndex)</dt> 
<dd>Sets port duplex, must be supplied with duplex and port &quot;ifIndex&quot;. <p>Speed choices are 'auto', 'half', 'full'.</p> <p>Crosses $c6500-&gt;<b>p_port()</b> with $c6500-&gt;<b>p_duplex()</b> to utilize port &quot;ifIndex&quot;.</p>  <pre>    Example:
    my %if_map = reverse %{$c6500-&gt;interfaces()};
    $c6500-&gt;set_i_duplex_admin('auto', $if_map{'FastEthernet0/1'})
        or die &quot;Couldn't change port duplex. &quot;,$c6500-&gt;error(1);
    </pre> </dd> 
<dt>$c6500-&gt;set_i_speed_admin(speed, ifIndex)</dt> 
<dd>Sets port speed, must be supplied with speed and port &quot;ifIndex&quot;. <p>Speed choices are '10', '100', '1000'.</p> <p>Crosses $c6500-&gt;<b>p_port()</b> with $c6500-&gt;<b>p_speed()</b> to utilize port &quot;ifIndex&quot;.</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::CiscoStack</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStack for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3::CiscoSwitch</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3::CiscoSwitch for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p>
