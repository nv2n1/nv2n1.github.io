---
title: "SNMP::Info::Layer3::CiscoFWSM(3)"
name: "snmp-info-layer3-ciscofwsm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-ciscofwsm/"
description: "SNMP::Info::Layer3::CiscoFWSM – SNMP Interface to Firewall Services Modules for features not covered elsewhere."
---

<p>SNMP::Info::Layer3::CiscoFWSM – SNMP Interface to Firewall Services Modules for features not covered elsewhere.</p> <h2>AUTHOR</h2>
<p>Brian De Wolf</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $fwsm = new SNMP::Info(
                                                AutoSpecify =&gt; 1,
                                                Debug       =&gt; 1,
                                                # These arguments are passed directly to SNMP::Session
                                                DestHost    =&gt; 'myswitch',
                                                Community   =&gt; 'public',
                                                Version     =&gt; 2
                                                )
        or die "Can't connect to DestHost.\n";
 my $class      = $fwsm-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Cisco Firewall Services Modules</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::CiscoStats</dt> 
 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStats for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2> <h3>Globals imported from SNMP::Info::CiscoStats</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$fwsm-&gt;<b>at_paddr()</b></dt> 
<dd>This function derives the at_paddr information from the <b>n2p_paddr()</b> table as the MIB to provide that information isn't supported on FWSM.</dd> 
<dt>$fwsm-&gt;<b>at_netaddr()</b></dt> 
<dd>This function derives the at_netaddr information from the <b>n2p_paddr()</b> table as the MIB to provide that information isn't supported on FWSM.</dd> 
<dt>$fwsm-&gt;<b>at_ifaddr()</b></dt> 
<dd>This function derives the at_ifaddr information from the <b>n2p_paddr()</b> table as the MIB to provide that information isn't supported on FWSM.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::CiscoStats</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
