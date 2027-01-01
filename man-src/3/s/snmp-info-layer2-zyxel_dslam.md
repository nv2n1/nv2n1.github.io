---
title: "SNMP::Info::Layer2::ZyXEL_DSLAM(3)"
name: "snmp-info-layer2-zyxel_dslam"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-zyxel_dslam/"
description: "SNMP::Info::Layer2::ZyXEL_DSLAM – SNMP Interface to ZyXEL DSLAM"
---

<p>SNMP::Info::Layer2::ZyXEL_DSLAM – SNMP Interface to ZyXEL DSLAM</p> <h2>AUTHOR</h2>
<p>Dmitry Sergienko (&quot;dmitry@trifle.net&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $zyxel = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myhub',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $zyxel-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a ZyXEL device through SNMP. See inherited classes' documentation for inherited methods.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ADSL-LINE-MIB</i></dt> 
 
<dt>Inherited Classes</dt> 
<dd>MIBs listed in &quot;Required MIBs&quot; in SNMP::Info::Layer2 and their inherited classes.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$zyxel-&gt;<b>vendor()</b></dt> 
<dd>Returns 'zyxel'</dd> 
<dt>$zyxel-&gt;<b>os()</b></dt> 
<dd>Returns 'zyxel'</dd> 
<dt>$zyxel-&gt;<b>os_ver()</b></dt> 
<dd>Culls Version from <b>description()</b></dd> 
<dt>$zyxel-&gt;<b>ip()</b></dt> 
<dd>Returns IP Address of DSLAM. <p>(&quot;ipAdEntAddr&quot;)</p> </dd> 
<dt>$zyxel-&gt;<b>model()</b></dt> 
<dd>Tries to cull out model out of the description field.</dd> 
<dt>$zyxel-&gt;<b>layers()</b></dt> 
<dd>Returns 00000011.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2> <h3>Overrides</h3>
<dl> 
<dt>$zyxel-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to map of IIDs to port name (&quot;ifDescr&quot;).</dd> 
<dt>$zyxel-&gt;<b>i_description()</b></dt> 
<dd>Returns reference to map of IIDs to human-set port description (profile name).</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
