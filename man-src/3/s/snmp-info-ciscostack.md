---
title: "SNMP::Info::CiscoStack(3)"
name: "snmp-info-ciscostack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscostack/"
description: "SNMP::Info::CiscoStack – SNMP Interface to data from CISCO-STACK-MIB"
---

<p>SNMP::Info::CiscoStack – SNMP Interface to data from CISCO-STACK-MIB</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $ciscostack = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $ciscostack-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::CiscoStack is a subclass of SNMP::Info that provides an interface to the &quot;CISCO-STACK-MIB&quot;. This MIB is used across the Catalyst family under CatOS and IOS.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-STACK-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<dl> 
<dt>$stack-&gt;<b>broadcast()</b></dt> 
<dd>(&quot;sysBroadcast&quot;)</dd> 
<dt>$stack-&gt;<b>fan()</b></dt> 
<dd>(&quot;chassisFanStatus&quot;)</dd> 
<dt>$stack-&gt;<b>model()</b></dt> 
<dd>(&quot;chassisModel&quot;)</dd> 
<dt>$stack-&gt;<b>netmask()</b></dt> 
<dd>(&quot;sysNetMask&quot;)</dd> 
<dt>$stack-&gt;<b>ps1_type()</b></dt> 
<dd>(&quot;chassisPs1Type&quot;)</dd> 
<dt>$stack-&gt;<b>ps2_type()</b></dt> 
<dd>(&quot;chassisPs2Type&quot;)</dd> 
<dt>$stack-&gt;<b>ps1_status()</b></dt> 
<dd>(&quot;chassisPs1Status&quot;)</dd> 
<dt>$stack-&gt;<b>ps2_status()</b></dt> 
<dd>(&quot;chassisPs2Status&quot;)</dd> 
<dt>$stack-&gt;<b>serial()</b></dt> 
<dd>(&quot;chassisSerialNumberString&quot;) or (&quot;chassisSerialNumber&quot;)</dd> 
<dt>$stack-&gt;<b>slots()</b></dt> 
<dd>(&quot;chassisNumSlots&quot;)</dd>
</dl> <h2>TABLE METHODS</h2> <h3>Interface Tables</h3>
<dl> 
<dt>$stack-&gt;<b>i_physical()</b></dt> 
<dd>Returns a map to IID for ports that are physical ports, not vlans, etc.</dd> 
<dt>$stack-&gt;<b>i_type()</b></dt> 
<dd>Crosses <b>p_port()</b> with <b>p_type()</b> and returns the results. <p>Overrides with &quot;ifType&quot; if <b>p_type()</b> isn't available.</p> </dd> 
<dt>$stack-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash of iid to current link duplex setting. <p>First checks for fixed gigabit ports which are always full duplex. Next, if the port is not operational and reported port duplex (&quot;portDuplex&quot;) is auto then the operational duplex can not be determined. Otherwise it uses the reported port duplex (&quot;portDuplex&quot;).</p> </dd> 
<dt>$stack-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of iid to administrative duplex setting. <p>First checks for fixed gigabit ports which are always full duplex. Next checks the port administrative speed (&quot;portAdminSpeed&quot;) which if set to autonegotiate then the duplex will also autonegotiate, otherwise it uses the reported port duplex (&quot;portDuplex&quot;).</p> </dd> 
<dt>$stack-&gt;<b>i_speed_admin()</b></dt> 
<dd>Returns reference to hash of iid to administrative speed setting. <p>&quot;portAdminSpeed&quot;</p> </dd> 
<dt>$stack-&gt;set_i_speed_admin(speed, ifIndex)</dt> 
<dd> <pre>    Sets port speed, must be supplied with speed and port C&lt;ifIndex&gt;
    Speed choices are 'auto', '10', '100', '1000'
    Crosses $stack-&gt;p_port() with $stack-&gt;p_duplex() to
    utilize port C&lt;ifIndex&gt;.
    Example:
    my %if_map = reverse %{$stack-&gt;interfaces()};
    $stack-&gt;set_i_speed_admin('auto', $if_map{'FastEthernet0/1'})
        or die &quot;Couldn't change port speed. &quot;,$stack-&gt;error(1);
    </pre> </dd> 
<dt>$stack-&gt;set_i_duplex_admin(duplex, ifIndex)</dt> 
<dd> <pre>    Sets port duplex, must be supplied with duplex and port C&lt;ifIndex&gt;
    Speed choices are 'auto', 'half', 'full'
    Crosses $stack-&gt;p_port() with $stack-&gt;p_duplex() to
    utilize port C&lt;ifIndex&gt;.
    Example:
    my %if_map = reverse %{$stack-&gt;interfaces()};
    $stack-&gt;set_i_duplex_admin('auto', $if_map{'FastEthernet0/1'})
        or die &quot;Couldn't change port duplex. &quot;,$stack-&gt;error(1);
    </pre> </dd>
</dl> <h3>Module table</h3>
<p>This table holds configuration information for each of the blades installed in the Catalyst device.</p>
<dl> 
<dt>$stack-&gt;<b>m_type()</b></dt> 
<dd>(&quot;moduleType&quot;)</dd> 
<dt>$stack-&gt;<b>m_model()</b></dt> 
<dd>(&quot;moduleModel&quot;)</dd> 
<dt>$stack-&gt;<b>m_serial()</b></dt> 
<dd>(&quot;moduleSerialNumber&quot;)</dd> 
<dt>$stack-&gt;<b>m_status()</b></dt> 
<dd>(&quot;moduleStatus&quot;)</dd> 
<dt>$stack-&gt;<b>m_name()</b></dt> 
<dd>(&quot;moduleName&quot;)</dd> 
<dt>$stack-&gt;<b>m_ports()</b></dt> 
<dd>(&quot;moduleNumPorts&quot;)</dd> 
<dt>$stack-&gt;<b>m_ports_status()</b></dt> 
<dd>Returns a list of space separated status strings for the ports. <p>To see the status of port 4 :</p>  <pre>    @ports_status = split(' ', $stack-&gt;m_ports_status() );
    $port4 = $ports_status[3];
    </pre> <p>(&quot;modulePortStatus&quot;)</p> </dd> 
<dt>$stack-&gt;<b>m_ports_hwver()</b></dt> 
<dd>(&quot;moduleHwVersion&quot;)</dd> 
<dt>$stack-&gt;<b>m_ports_fwver()</b></dt> 
<dd>(&quot;moduleFwVersion&quot;)</dd> 
<dt>$stack-&gt;<b>m_ports_swver()</b></dt> 
<dd>(&quot;moduleSwVersion&quot;)</dd> 
<dt>$stack-&gt;<b>m_ports_ip()</b></dt> 
<dd>(&quot;moduleIPAddress&quot;)</dd> 
<dt>$stack-&gt;<b>m_ports_sub1()</b></dt> 
<dd>(&quot;moduleSubType&quot;)</dd> 
<dt>$stack-&gt;<b>m_ports_sub2()</b></dt> 
<dd>(&quot;moduleSubType2&quot;)</dd>
</dl> <h3>Modules - Router Blades</h3>
<dl> 
<dt>$stack-&gt;<b>m_ip()</b></dt> 
<dd>(&quot;moduleIPAddress&quot;)</dd> 
<dt>$stack-&gt;<b>m_sub1()</b></dt> 
<dd>(&quot;moduleSubType&quot;)</dd> 
<dt>$stack-&gt;<b>m_sub2()</b></dt> 
<dd>(&quot;moduleSubType2&quot;)</dd>
</dl> <h3>Port Entry Table (&quot;CISCO-STACK-MIB::portTable&quot;)</h3>
<dl> 
<dt>$stack-&gt;<b>p_name()</b></dt> 
<dd>(&quot;portName&quot;)</dd> 
<dt>$stack-&gt;<b>p_type()</b></dt> 
<dd>(&quot;portType&quot;)</dd> 
<dt>$stack-&gt;<b>p_status()</b></dt> 
<dd>(&quot;portOperStatus&quot;)</dd> 
<dt>$stack-&gt;<b>p_status2()</b></dt> 
<dd>(&quot;portAdditionalStatus&quot;)</dd> 
<dt>$stack-&gt;<b>p_speed()</b></dt> 
<dd>(&quot;portAdminSpeed&quot;)</dd> 
<dt>$stack-&gt;<b>p_duplex()</b></dt> 
<dd>(&quot;portDuplex&quot;)</dd> 
<dt>$stack-&gt;<b>p_port()</b></dt> 
<dd>(&quot;portIfIndex&quot;)</dd> 
<dt>$stack-&gt;<b>p_rx_flow_control()</b></dt> 
<dd>Can be either &quot;on&quot; &quot;off&quot; or &quot;disagree&quot; <p>&quot;Indicates the receive flow control operational status of the port. If the port could not agree with the far end on a link protocol, its operational status will be <b>disagree</b>(3).&quot;</p> <p>&quot;portOperRxFlowControl&quot;</p> </dd> 
<dt>$stack-&gt;<b>p_tx_flow_control()</b></dt> 
<dd>Can be either &quot;on&quot; &quot;off&quot; or &quot;disagree&quot; <p>&quot;Indicates the transmit flow control operational status of the port. If the port could not agree with the far end on a link protocol, its operational status will be <b>disagree</b>(3).&quot;</p> <p>&quot;portOperTxFlowControl&quot;</p> </dd> 
<dt>$stack-&gt;<b>p_rx_flow_control_admin()</b></dt> 
<dd>Can be either &quot;on&quot; &quot;off&quot; or &quot;desired&quot; <p>&quot;Indicates the receive flow control administrative status set on the port. If the status is set to <b>on</b>(1), the port will require the far end to send flow control. If the status is set to <b>off</b>(2), the port will not allow far end to send flow control. If the status is set to <b>desired</b>(3), the port will allow the far end to send the flow control.&quot;</p> <p>&quot;portAdminRxFlowControl&quot;</p> </dd> 
<dt>$stack-&gt;<b>p_tx_flow_control_admin()</b></dt> 
<dd>Can be either &quot;on&quot; &quot;off&quot; or &quot;desired&quot; <p>&quot;Indicates the transmit flow control administrative status set on the port. If the status is set to <b>on</b>(1), the port will send flow control to the far end. If the status is set to <b>off</b>(2), the port will not send flow control to the far end. If the status is set to <b>desired</b>(3), the port will send flow control to the far end if the far end supports it.&quot;</p> <p>&quot;portAdminTxFlowControl&quot;</p> </dd>
</dl> <h3>Port Capability Table (&quot;CISCO-STACK-MIB::portCpbTable&quot;)</h3>
<dl> 
<dt>$stack-&gt;<b>p_speed_admin()</b></dt> 
<dd>(&quot;portCpbSpeed&quot;)</dd> 
<dt>$stack-&gt;<b>p_duplex_admin()</b></dt> 
<dd>(&quot;portCpbDuplex&quot;)</dd>
</dl> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$stack-&gt;<b>munge_port_status()</b></dt> 
<dd>Munges binary byte describing each port into ascii, and returns an ascii list separated by spaces.</dd>
</dl>
