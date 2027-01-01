---
title: "SNMP::Info::Layer7::Liebert(3)"
name: "snmp-info-layer7-liebert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7-liebert/"
description: "SNMP::Info::Layer7::Liebert – SNMP Interface to Liebert devices"
---

<p>SNMP::Info::Layer7::Liebert – SNMP Interface to Liebert devices</p> <h2>AUTHOR</h2>
<p>Netdisco Developers</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $liebert = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myhub',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $liebert-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to information obtainable from a Liebert device through SNMP. See inherited classes' documentation for inherited methods.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer7</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>LIEBERT-GP-AGENT-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer7 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$liebert-&gt;<b>vendor()</b></dt> 
<dd>Returns 'liebert'</dd> 
<dt>$liebert-&gt;<b>os()</b></dt> 
<dd>Returns 'LiebertOS'</dd> 
<dt>$liebert-&gt;<b>os_ver()</b></dt> 
<dd>(&quot;lgpAgentDeviceFirmwareVersion.1&quot;)</dd> 
<dt>$liebert-&gt;<b>model()</b></dt> 
<dd>(&quot;lgpAgentDeviceModel.1&quot;)</dd> 
<dt>$liebert-&gt;<b>serial()</b></dt> 
<dd>(&quot;lgpAgentDeviceSerialNumber.1&quot;)</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer7</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer7 for details.</p> <h2>TABLE METHODS</h2> <h3>Table Methods imported from SNMP::Info::Layer7</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer7 for details.</p>
