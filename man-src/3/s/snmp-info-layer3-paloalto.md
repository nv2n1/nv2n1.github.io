---
title: "SNMP::Info::Layer3::PaloAlto(3)"
name: "snmp-info-layer3-paloalto"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-paloalto/"
description: "SNMP::Info::Layer3::PaloAlto – SNMP Interface to Palo Alto devices"
---

<p>SNMP::Info::Layer3::PaloAlto – SNMP Interface to Palo Alto devices</p> <h2>AUTHORS</h2>
<p>Max Kosmach</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $pa = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $pa-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Palo Alto devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>PAN-COMMON-MIB</i></dt> 
 
<dt><i>PAN-PRODUCTS-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$pa-&gt;<b>vendor()</b></dt> 
<dd>Returns 'palo alto networks'.</dd> 
<dt>$pa-&gt;<b>os()</b></dt> 
<dd>Returns 'PAN-OS'.</dd> 
<dt>$pa-&gt;<b>model()</b></dt> 
<dd>Returns the value of &quot;panChassisType.0&quot;.</dd> 
<dt>$pa-&gt;<b>os_ver()</b></dt> 
<dd>Returns the value of &quot;panSysSwVersion.0&quot;.</dd> 
<dt>$pa-&gt;<b>serial()</b></dt> 
<dd>Returns the value of &quot;panSysSerialNumber.0&quot;.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$pa-&gt;<b>layers()</b></dt> 
<dd>Returns 01001100. Palo Alto doesn't report layers, modified to reflect Layer 3,4,7 functionality.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p>
