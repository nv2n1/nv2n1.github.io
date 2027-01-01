---
title: "SNMP::Info::Layer3::Pica8(3)"
name: "snmp-info-layer3-pica8"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-pica8/"
description: "SNMP::Info::Layer3::Pica8 – SNMP Interface to L3 Devices, Pica8"
---

<p>SNMP::Info::Layer3::Pica8 – SNMP Interface to L3 Devices, Pica8</p> <h2>AUTHORS</h2>
<p>Jeroen van Ingen</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $pica8 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $pica8-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Pica8 devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>PICA-PRIVATE-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$pica8-&gt;<b>vendor()</b></dt> 
<dd>Returns 'pica8'</dd> 
<dt>$pica8-&gt;<b>model()</b></dt> 
<dd>Returns the model name extracted from &quot;sysDescr&quot;.</dd> 
<dt>$pica8-&gt;<b>os()</b></dt> 
<dd>Returns the OS extracted from &quot;sysDescr&quot;.</dd> 
<dt>$pica8-&gt;<b>os_ver()</b></dt> 
<dd>Returns the OS version extracted from &quot;sysDescr&quot;.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p>
