---
title: "SNMP::Info::Layer3::SilverPeak(3)"
name: "snmp-info-layer3-silverpeak"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-silverpeak/"
description: "SNMP::Info::Layer3::SilverPeak – SNMP Interface to SilverPeak devices."
---

<p>SNMP::Info::Layer3::SilverPeak – SNMP Interface to SilverPeak devices.</p> <h2>AUTHOR</h2>
<p>Netdisco Developers</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $silverpeak = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $silverpeak-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for SilverPeak devices.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<p><i>SILVERPEAK-MGMT-MIB</i></p>
<p><i>SILVERPEAK-PRODUCTS-MIB</i></p>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$silverpeak-&gt;<b>vendor()</b></dt> 
<dd>Returns 'silverpeak'</dd> 
<dt>$silverpeak-&gt;<b>model()</b></dt> 
<dd>Returns the chassis model. <p>(&quot;SILVERPEAK-PRODUCTS-MIB::model&quot;)</p> </dd> 
<dt>$silverpeak-&gt;<b>os()</b></dt> 
<dd>Returns 'silverpeak'</dd> 
<dt>$silverpeak-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from (&quot;spsSystemVersion&quot;).</dd> 
<dt>$silverpeak-&gt;<b>serial()</b></dt> 
<dd>Returns the chassis serial number. <p>(&quot;spsSystemSerial&quot;)</p> </dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$silverpeak-&gt;<b>uptime()</b></dt> 
<dd>returns spsSystemUptime</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>AUTHOR</h3>
<p>Written and contributed by Muris Boric. Many thanks!</p>
