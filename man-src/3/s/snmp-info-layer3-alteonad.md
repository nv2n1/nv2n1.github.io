---
title: "SNMP::Info::Layer3::AlteonAD(3)"
name: "snmp-info-layer3-alteonad"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-alteonad/"
description: "SNMP::Info::Layer3::AlteonAD – SNMP Interface to Radware Alteon ADC Switches."
---

<p>SNMP::Info::Layer3::AlteonAD – SNMP Interface to Radware Alteon ADC Switches.</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $alteon = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $alteon-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for Radware Alteon Series ADC switches and Nortel BladeCenter Layer2-3 GbE Switch Modules.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ALTEON-ROOT-MIB</i></dt> 
 
<dt><i>ALTEON-TIGON-SWITCH-MIB</i></dt> 
 
<dt><i>ALTEON-TS-PHYSICAL-MIB</i></dt> 
 
<dt><i>ALTEON-TS-NETWORK-MIB</i></dt> 
 
<dt><i>ALTEON-CS-PHYSICAL-MIB</i></dt> 
 
<dt><i>ALTEON-CHEETAH-SWITCH-MIB</i></dt> 
 
<dt><i>ALTEON-CHEETAH-NETWORK-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$alteon-&gt;<b>model()</b></dt> 
<dd>Returns model type. Checks $alteon-&gt;<b>id()</b> against the <i>ALTEON-ROOT-MIB</i> and then parses out &quot;aceswitch&quot;, &quot;aws&quot;, and &quot;ods&quot; replaces &quot;acedirector&quot; with AD, and replaces copperModule/fiberModule with BladeCenter GbESM.</dd> 
<dt>$alteon-&gt;<b>vendor()</b></dt> 
<dd>Returns 'radware'</dd> 
<dt>$alteon-&gt;<b>os()</b></dt> 
<dd>Returns 'alteon'</dd> 
<dt>$alteon-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version reported by &quot;agSoftwareVersion&quot;</dd> 
<dt>$alteon-&gt;<b>tftp_action()</b></dt> 
<dd>(&quot;agTftpAction&quot;)</dd> 
<dt>$alteon-&gt;<b>tftp_host()</b></dt> 
<dd>(&quot;agTftpServer&quot;)</dd> 
<dt>$alteon-&gt;<b>tftp_file()</b></dt> 
<dd>(&quot;agTftpCfgFileName&quot;)</dd> 
<dt>$alteon-&gt;<b>tftp_result()</b></dt> 
<dd>(&quot;agTftpLastActionStatus&quot;)</dd> 
<dt>$alteon-&gt;<b>fan()</b></dt> 
<dd>(&quot;hwFanStatus&quot;)</dd> 
<dt>$alteon-&gt;<b>ps1_status()</b></dt> 
<dd>Returns status of primary power supply</dd> 
<dt>$alteon-&gt;<b>ps2_status()</b></dt> 
<dd>Returns status of redundant power supply</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$alteon-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical port. <p>Utilizes description for network interfaces. Ports are determined by formula (&quot;ifIndex mod 256&quot;).</p> </dd> 
<dt>$alteon-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash. Maps port operational duplexes to IIDs.</dd> 
<dt>$alteon-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash. Maps port admin duplexes to IIDs.</dd> 
<dt>$alteon-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the PVID or default VLAN.</dd> 
<dt>$alteon-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the egress list for the port.  <pre>  Example:
  my $interfaces = $alteon-&gt;interfaces();
  my $vlans      = $alteon-&gt;i_vlan_membership();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $vlan = join(',', sort(@{$vlans-&gt;{$iid}}));
    print &quot;Port: $port VLAN: $vlan\n&quot;;
  }
    </pre> </dd> 
<dt>$alteon-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd> 
<dt>$alteon-&gt;<b>v_index()</b></dt> 
<dd>Returns VLAN IDs</dd> 
<dt>$alteon-&gt;<b>v_name()</b></dt> 
<dd>Human-entered name for vlans.</dd> 
<dt>$alteon-&gt;<b>i_name()</b></dt> 
<dd>Maps (&quot;agPortCurCfgPortName&quot;) to port and returns the human set port name if exists.</dd> 
<dt>$alteon-&gt;<b>bp_index()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the Bridge Table.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
