---
title: "SNMP::Info::Layer3::Pf(3)"
name: "snmp-info-layer3-pf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-pf/"
description: "SNMP::Info::Layer3::Pf – SNMP Interface to FreeBSD-Based Firewalls using Pf /Pf Sense"
---

<p>SNMP::Info::Layer3::Pf – SNMP Interface to FreeBSD-Based Firewalls using Pf /Pf Sense</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $pf = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $pf-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for FreeBSD PF-Based devices</p> <h2>LLDP Support</h2>
<p>LLDP Support is included but untested in this Device Class. It is reported that the available CDP/LLDP modules for net-snmp don't work on FreeBSD (on which pfSense is based) as they assume certain Linux specific Ethernet structures. This problem is apparently solved on PF based firewall appliances by using the ladvd package, for which a port may be found here: &lt;http://www.freshports.org/net/ladvd/&gt;. I'm not sure if this module ties into Net-SNMP or not.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>FOKUS-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$pf-&gt;<b>vendor()</b></dt> 
<dd>Returns 'freebsd'</dd> 
<dt>$pf-&gt;<b>model()</b></dt> 
<dd>Grabs the os version from &quot;sysDescr&quot;</dd> 
<dt>$pf-&gt;<b>os()</b></dt> 
<dd>Returns 'Pf'</dd> 
<dt>$pf-&gt;<b>os_ver()</b></dt> 
<dd>Tries to reference $pf-&gt;<b>id()</b> to one of the product MIBs listed above. Will probably return a truncation of the default OID for pf-based systems &quot;enterprises.12325.1.1.2.1.1&quot;.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
