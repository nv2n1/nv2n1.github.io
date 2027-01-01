---
title: "SNMP::Info::Layer3::F5(3)"
name: "snmp-info-layer3-f5"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-f5/"
description: "SNMP::Info::Layer3::F5 – SNMP Interface to F5 network devices."
---

<p>SNMP::Info::Layer3::F5 – SNMP Interface to F5 network devices.</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $f5 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $f5-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for F5 network devices.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>F5-BIGIP-COMMON-MIB</i></dt> 
 
<dt><i>F5-BIGIP-SYSTEM-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$f5-&gt;<b>model()</b></dt> 
<dd>Return (&quot;sysPlatformInfoMarketingName&quot;), otherwise tries to reference $f5-&gt;<b>id()</b> to <i>F5-BIGIP-COMMON-MIB</i>.</dd> 
<dt>$f5-&gt;<b>vendor()</b></dt> 
<dd>Returns 'f5'</dd> 
<dt>$f5-&gt;<b>os()</b></dt> 
<dd>Returns 'f5'</dd> 
<dt>$f5-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version reported by &quot;sysProductVersion&quot;</dd> 
<dt>$f5-&gt;<b>fan()</b></dt> 
<dd>Combines (&quot;sysChassisFanStatus&quot;) into a single string.</dd> 
<dt>$f5-&gt;<b>ps1_status()</b></dt> 
<dd>Returns status of primary power supply</dd> 
<dt>$f5-&gt;<b>ps2_status()</b></dt> 
<dd>Returns status of redundant power supply</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$f5-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash. Maps port operational duplexes to IIDs. <p>(&quot;sysInterfaceMediaActiveDuplex&quot;).</p> </dd> 
<dt>$f5-&gt;<b>i_mtu()</b></dt> 
<dd>Returns reference to hash. Maps port operational MTU to IIDs <p>(&quot;sysInterfaceMtu&quot;).</p> </dd> 
<dt>$f5-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the default VLAN.</dd> 
<dt>$f5-&gt;<b>i_vlan_membership()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs.  <pre>  Example:
  my $interfaces = $f5-&gt;interfaces();
  my $vlans      = $f5-&gt;i_vlan_membership();
  foreach my $iid (sort keys %$interfaces) {
    my $port = $interfaces-&gt;{$iid};
    my $vlan = join(',', sort(@{$vlans-&gt;{$iid}}));
    print &quot;Port: $port VLAN: $vlan\n&quot;;
  }
    </pre> </dd> 
<dt>$f5-&gt;<b>i_vlan_membership_untagged()</b></dt> 
<dd>Returns reference to hash of arrays: key = &quot;ifIndex&quot;, value = array of VLAN IDs. These are the VLANs which are members of the untagged egress list for the port.</dd> 
<dt>$f5-&gt;<b>v_index()</b></dt> 
<dd>Returns VLAN IDs</dd> 
<dt>$f5-&gt;<b>v_name()</b></dt> 
<dd>Human-entered name for vlans.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
