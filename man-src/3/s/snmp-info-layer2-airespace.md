---
title: "SNMP::Info::Layer2::Airespace(3)"
name: "snmp-info-layer2-airespace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-airespace/"
description: "SNMP::Info::Layer2::Airespace – SNMP Interface to Cisco (Airespace) Wireless Controllers"
---

<p>SNMP::Info::Layer2::Airespace – SNMP Interface to Cisco (Airespace) Wireless Controllers</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    #Let SNMP::Info determine the correct subclass for you.
    my $airespace = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $airespace-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from Cisco (Airespace) Wireless Controllers through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Airespace</dt> 
 
<dt>SNMP::Info::CDP</dt> 
 
<dt>SNMP::Info::Bridge</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-LWAPP-DOT11-CLIENT-MIB</i></dt> 
 
<dt><i>CISCO-LWAPP-DOT11-MIB</i></dt> 
 
<dt><i>CISCO-LWAPP-AP-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Airespace for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::CDP for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::Bridge for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$airespace-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'</dd> 
<dt>$airespace-&gt;<b>os()</b></dt> 
<dd>Returns 'cisco'</dd> 
<dt>$airespace-&gt;<b>model()</b></dt> 
<dd>(&quot;agentInventoryMachineModel&quot;)</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Airespace</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Airespace for details.</p> <h3>Global Methods imported from SNMP::Info::CDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CDP for details.</p> <h3>Globals imported from SNMP::Info::Bridge</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Bridge for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt><b>cd11_mac()</b></dt> 
<dd>Returns client radio interface MAC addresses.</dd> 
<dt><b>cd11_txrate()</b></dt> 
<dd>Returns client transmission speed in Mbs.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt><b>i_mac()</b></dt> 
<dd>Adds AP Ethernet MAC as port mac on radio ports from &quot;CISCO-LWAPP-AP-MIB&quot;.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Airespace</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Airespace for details.</p> <h3>Table Methods imported from SNMP::Info::CDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CDP for details.</p> <h3>Table Methods imported from SNMP::Info::Bridge</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Bridge for details.</p> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt><b>munge_cd11n_ch_bw()</b></dt> 
<dd>Converts 802.11n channel bandwidth to either 20 or 40.</dd> 
<dt><b>munge_cd11_proto()</b></dt> 
<dd>Converts 802.11n 2.4Ghz to 1 and 5Ghz to 2 to correspond to the (&quot;cldHtMacOperationsTable&quot;) index.</dd> 
<dt><b>munge_cd11_rateset()</b></dt> 
<dd>Converts rate set to array.</dd>
</dl>
