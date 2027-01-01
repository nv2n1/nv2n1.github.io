---
title: "SNMP::Info::Layer3::AlcatelLucent(3)"
name: "snmp-info-layer3-alcatellucent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-alcatellucent/"
description: "SNMP::Info::Layer3::AlcatelLucent – SNMP Interface to Alcatel-Lucent OmniSwitch"
---

<p>SNMP::Info::Layer3::AlcatelLucent – SNMP Interface to Alcatel-Lucent OmniSwitch</p> <h2>AUTHOR</h2>
<p>Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $alu = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $alu-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Alcatel-Lucent OmniSwitch devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::MAU</dt> 
 
<dt>SNMP::Info::LLDP</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ALCATEL-IND1-DEVICES</i></dt> 
 
<dt><i>ALCATEL-IND1-CHASSIS-MIB</i></dt> 
 
<dt><i>ALU-POWER-ETHERNET-MIB</i></dt> 
<dd>Note that Alcatel-Lucent distributes their own proprietary version of the <i>POWER-ETHERNET-MIB</i>, but the MIB module name that they distribute is simply <i>POWER-ETHERNET-MIB</i>. This module must be hand-edited to change the module name to <i>ALU-POWER-ETHERNET-MIB</i> so that it can be used simultaneously with the standard <i>POWER-ETHERNET-MIB</i>.</dd> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::MAU for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::LLDP for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$alu-&gt;<b>vendor()</b></dt> 
<dd>Returns 'alcatel-lucent'</dd> 
<dt>$alu-&gt;<b>model()</b></dt> 
<dd>Tries to reference $alu-&gt;<b>id()</b> to one of the product MIBs listed above <p>Removes 'device' from the name for readability.</p> </dd> 
<dt>$alu-&gt;<b>os()</b></dt> 
<dd>Returns 'AOS'</dd> 
<dt>$alu-&gt;<b>os_ver()</b></dt> 
<dd>Grabs the os version from &quot;sysDescr&quot;</dd> 
<dt>$alu-&gt;<b>ps1_type()</b></dt> 
<dd>Return the type of the first power supply from the <i>ENTITY-MIB</i></dd> 
<dt>$alu-&gt;<b>ps2_type()</b></dt> 
<dd>Return the type of the second power supply from the <i>ENTITY-MIB</i></dd> 
<dt>$alu-&gt;<b>ps1_status()</b></dt> 
<dd>Return the status of the first power supply from the <i>ALCATEL-IND1-CHASSIS-MIB</i></dd> 
<dt>$alu-&gt;<b>ps2_status()</b></dt> 
<dd>Return the status of the second power supply from the <i>ALCATEL-IND1-CHASSIS-MIB</i></dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Global Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$alu-&gt;<b>interfaces()</b></dt> 
<dd>Returns interface name from &quot;ifName&quot;, since the default return value of &quot;ifDescr&quot; includes the OS version.</dd> 
<dt>$alu-&gt;<b>bp_index()</b></dt> 
<dd>Work around various bugs in the <i>BRIDGE-MIB</i> and <i>Q-BRIDGE-MIB</i> implementations, by returning both &quot;ifIndex&quot; and &quot;dot1dBasePort&quot; mappings to &quot;ifIndex&quot; values.</dd> 
<dt>$alu-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns info from <i>MAU-MIB</i></dd> 
<dt>$alu-&gt;<b>i_speed_admin()</b></dt> 
<dd>Returns info from <i>MAU-MIB</i></dd> 
<dt>$alu-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>Returns the &quot;ifIndex&quot; value for power-ethernet ports using the OmniSwitch algorithm.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p> <h3>Table Methods imported from SNMP::Info::LLDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::LLDP for details.</p>
