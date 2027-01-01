---
title: "SNMP::Info::Layer3::Genua(3)"
name: "snmp-info-layer3-genua"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-genua/"
description: "SNMP::Info::Layer3::Genua – SNMP Interface to Genua security devices"
---

<p>SNMP::Info::Layer3::Genua – SNMP Interface to Genua security devices</p> <h2>AUTHOR</h2>
<p>Netdisco Developers</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $genua = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myhub',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $genua-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to information obtainable from a Genua security device through SNMP. See inherited classes' documentation for inherited methods.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$genua-&gt;<b>vendor()</b></dt> 
<dd>Returns 'genua'</dd> 
<dt>$genua-&gt;<b>os()</b></dt> 
<dd>(&quot;infoSoftwareversion&quot;)</dd> 
<dt>$genua-&gt;<b>os_ver()</b></dt> 
<dd>(&quot;infoRelease&quot;) and (&quot;infoPatchlevel&quot;)</dd> 
<dt>$genua-&gt;<b>model()</b></dt> 
<dd>(&quot;infoHardwareversion&quot;)</dd> 
<dt>$genua-&gt;<b>serial()</b></dt> 
<dd>(&quot;infoSerialnumber&quot;)</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
