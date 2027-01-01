---
title: "SNMP::Info::Layer2::CiscoSB(3)"
name: "snmp-info-layer2-ciscosb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-ciscosb/"
description: "SNMP::Info::Layer2::CiscoSB – SNMP Interface to Cisco Small Business series"
---

<p>SNMP::Info::Layer2::CiscoSB – SNMP Interface to Cisco Small Business series</p> <h2>AUTHOR</h2>
<p>Nic Bernstein (shamelessly stolen from Max Baker's Aironet code)</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $ciscosb = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $ciscosb-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides interface to SNMP Data available on Cisco Small Business (nee LinkSys) managed switches. [i.e. those matching <b>enterprises</b>(1).<b>cisco</b>(9).<b>otherEnterprises</b>(6).<b>ciscosb</b>(1)]</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::CDP</dt> 
 
<dt>SNMP::Info::CiscoConfig</dt> 
 
<dt>SNMP::Info::CiscoStats</dt> 
 
<dt>SNMP::Info::EtherLike</dt> 
 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCOSB-DEVICEPARAMS-MIB</i></dt> 
 
<dt><i>CISCOSB-POE-MIB</i></dt> 
 
<dt>Inherited Classes</dt> 
<dd>MIBs required by the inherited classes listed above.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$ciscosb-&gt;<b>mac()</b></dt> 
<dd>Returns mac from (&quot;rndBasePhysicalAddress&quot;)</dd> 
<dt>$ciscosb-&gt;<b>os_ver()</b></dt> 
<dd>Returns software version (&quot;entPhysicalSoftwareRev&quot;)</dd> 
<dt>$ciscosb-&gt;<b>serial()</b></dt> 
<dd>Returns serial number of unit (&quot;entPhysicalSerialNum&quot;)</dd> 
<dt>$ciscosb-&gt;<b>model()</b></dt> 
<dd>Returns model and hardware revision of unit (&quot;entPhysicalModelName+entPhysicalHardwareRev&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$ciscosb-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'.</dd> 
<dt>$ciscosb-&gt;<b>os()</b></dt> 
<dd>Returns 'ros'.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Globals imported from SNMP::Info::EtherLike</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::EtherLike for details.</p> <h2>TABLE METHODS</h2>
<dl> 
<dt>$ciscosb-&gt;<b>peth_port_power()</b></dt> 
<dd>Power supplied by PoE ports, in milliwatts. (&quot;rlPethPsePortOutputPower&quot;)</dd> 
<dt>$ciscosb-&gt;<b>i_duplex()</b></dt> 
<dd>Return duplex based upon the result of EtherLike-&gt;<b>el_duplex()</b>.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$ciscosb-&gt;<b>interfaces()</b></dt> 
<dd>Uses the <b>i_name()</b> field.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Table Methods imported from SNMP::Info::EtherLike</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::EtherLike for details.</p>
