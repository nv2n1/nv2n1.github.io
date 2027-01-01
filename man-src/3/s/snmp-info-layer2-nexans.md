---
title: "SNMP::Info::Layer2::Nexans(3)"
name: "snmp-info-layer2-nexans"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-nexans/"
description: "SNMP::Info::Layer2::Nexans – SNMP Interface to Nexans network devices."
---

<p>SNMP::Info::Layer2::Nexans – SNMP Interface to Nexans network devices.</p> <h2>AUTHOR</h2>
<p>Christoph Neuhaus</p> <h2>SYNOPSIS</h2>
<p># Let SNMP::Info determine the correct subclass for you.</p><pre><code>    my $nexans = new SNMP::Info(
                            AutoSpecify =&gt; 1,
                            Debug       =&gt; 1,
                            DestHost    =&gt; 'myswitch',
                            Community   =&gt; 'public',
                            Version     =&gt; 2
                            )
    or die "Can't connect to DestHost.\n";
    my $class = $nexans-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for Nexans network devices.</p>
<p>tested devices:</p>

<pre>    fiberSwitch100BmPlus version 3.61
    gigaSwitch641DeskSfpTp version 3.68, 4.14W
    gigaSwitchV3d2SfpSfp version 3.68, 4.02, 4.02B, 4.10C, 4,14W
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>NEXANS</i></dt> 
 
<dt><i>NEXANS-BM</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$nexans-&gt;<b>vendor()</b></dt> 
<dd>Returns 'nexans'</dd> 
<dt>$nexans-&gt;<b>model()</b></dt> 
<dd>Returns the chassis model.</dd> 
<dt>$nexans-&gt;<b>os()</b></dt> 
<dd>Returns 'nexanos'</dd> 
<dt>$nexans-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version.</dd> 
<dt>$nexans-&gt;<b>serial()</b></dt> 
<dd>Returns the chassis serial number. <p>(&quot;infoSeriesNo&quot;)</p> </dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$nexans-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to map of IIDs to human-set port name.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt><b>munge_i_duplex()</b></dt> 
<dd>Converts duplex returned by &quot;portLinkState&quot; to either 'full' or 'half'.</dd> 
<dt><b>munge_i_duplex_admin()</b></dt> 
<dd>Converts duplex returned by &quot;portSpeedDuplexSetup&quot; to either 'full', 'half', or 'auto'.</dd>
</dl>
