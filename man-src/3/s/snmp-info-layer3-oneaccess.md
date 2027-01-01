---
title: "SNMP::Info::Layer3::OneAccess(3)"
name: "snmp-info-layer3-oneaccess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-oneaccess/"
description: "SNMP::Info::Layer3::OneAccess – SNMP Interface to OneAccess routers."
---

<p>SNMP::Info::Layer3::OneAccess – SNMP Interface to OneAccess routers.</p> <h2>AUTHORS</h2>
<p>Rob Woodward</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $oneos = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $oneos-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for OneAccess routers.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ONEACCESS-GLOBAL-REG</i></dt> 
 
<dt><i>ONEACCESS-SYS-MIB</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See SNMP::Info::Layer3 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$oneos-&gt;<b>oa_model()</b></dt> 
<dd>Returns the hardware model from &quot;oacExpIMSysHwcProductName.0&quot;.</dd> 
<dt>$oneos-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$oneos-&gt;<b>model()</b></dt> 
<dd>Returns oa_model() with a fallback to e_model() from SNMP::Info::Entity.</dd> 
<dt>$oneos-&gt;<b>os()</b></dt> 
<dd>Returns 'oneos'.</dd> 
<dt>$oneos-&gt;<b>vendor()</b></dt> 
<dd>Returns 'oneaccess'.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p>
