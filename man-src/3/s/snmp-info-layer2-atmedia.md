---
title: "SNMP::Info::Layer2::Atmedia(3)"
name: "snmp-info-layer2-atmedia"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-atmedia/"
description: "SNMP::Info::Layer2::Atmedia – SNMP Interface to atmedia encryptors"
---

<p>SNMP::Info::Layer2::Atmedia – SNMP Interface to atmedia encryptors</p> <h2>AUTHOR</h2>
<p>Netdisco Developers</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $atmedia = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myhub',
                          Community   =&gt; 'public',
                          Version     =&gt; 1
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $atmedia-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to information obtainable from a atmedia encryptor through SNMP. See inherited classes' documentation for inherited methods.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$atmedia-&gt;<b>vendor()</b></dt> 
<dd>Returns 'atmedia'</dd> 
<dt>$atmedia-&gt;<b>os()</b></dt> 
<dd>Returns 'Atmedia-OS'</dd> 
<dt>$atmedia-&gt;<b>os_ver()</b></dt> 
<dd>(&quot;acSoftVersion&quot;)</dd> 
<dt>$atmedia-&gt;<b>model()</b></dt> 
<dd>(&quot;acDescr&quot;)</dd> 
<dt>$atmedia-&gt;<b>serial()</b></dt> 
<dd>(&quot;acSerialNumber&quot;)</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
