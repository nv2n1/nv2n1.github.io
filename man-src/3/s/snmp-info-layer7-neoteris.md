---
title: "SNMP::Info::Layer7::Neoteris(3)"
name: "snmp-info-layer7-neoteris"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7-neoteris/"
description: "SNMP::Info::Layer7::Neoteris – SNMP Interface to Pulse Secure / Juniper SSL VPN appliances"
---

<p>SNMP::Info::Layer7::Neoteris – SNMP Interface to Pulse Secure / Juniper SSL VPN appliances</p> <h2>AUTHORS</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $neoteris = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $neoteris-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Pulse Secure / Juniper SSL VPN appliances</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer7</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>PULSESECURE-PSG-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer7 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$neoteris-&gt;<b>vendor()</b></dt> 
<dd>Returns 'pulsesecure'.</dd> 
<dt>$neoteris-&gt;<b>model()</b></dt> 
<dd>Translates $neoteris-&gt;<b>id()</b> to it's model name, stripping the leading 'ive'.</dd> 
<dt>$neoteris-&gt;<b>os()</b></dt> 
<dd>Returns 'ive'.</dd> 
<dt>$neoteris-&gt;<b>os_ver()</b></dt> 
<dd>&quot;productVersion&quot; without trailing newline.</dd> 
<dt>$neoteris-&gt;<b>cpu()</b></dt> 
<dd>&quot;iveCpuUtil&quot;</dd> 
<dt>$neoteris-&gt;<b>serial()</b></dt> 
<dd>Returns ''.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer7</h3>
<p>See documentation in SNMP::Info::Layer7 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer7</h3>
<p>See documentation in SNMP::Info::Layer7 for details.</p>
