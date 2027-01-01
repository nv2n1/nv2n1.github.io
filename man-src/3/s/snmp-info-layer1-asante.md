---
title: "SNMP::Info::Layer1::Asante(3)"
name: "snmp-info-layer1-asante"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer1-asante/"
description: "SNMP::Info::Layer1::Asante – SNMP Interface to old Asante 1012 Hubs"
---

<p>SNMP::Info::Layer1::Asante – SNMP Interface to old Asante 1012 Hubs</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $asante = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $asante-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from an Asante device through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer1</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ASANTE-AH1012-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer1 for its MIB requirements.</p> <h2>GLOBALS</h2> <h3>Overrides</h3>
<dl> 
<dt>$asante-&gt;<b>os()</b></dt> 
<dd>Returns 'asante'</dd> 
<dt>$asante-&gt;<b>os_ver()</b></dt> 
<dd>Culls software version from <b>description()</b></dd> 
<dt>$asante-&gt;<b>vendor()</b></dt> 
<dd>Returns 'asante'</dd> 
<dt>$asante-&gt;<b>model()</b></dt> 
<dd>Cross references $asante-&gt;<b>id()</b> to the <i>ASANTE-AH1012-MIB</i> and returns the results.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer1</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer1 for details.</p> <h2>TABLE METHODS</h2> <h3>Overrides</h3>
<dl> 
<dt>$asante-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port.</dd> 
<dt>$asante-&gt;<b>i_description()</b></dt> 
<dd>Description of the interface.</dd> 
<dt>$asante-&gt;<b>i_mac()</b></dt> 
<dd>MAC address of the interface. Note this is just the MAC of the port, not anything connected to it.</dd> 
<dt>$asante-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to map of IIDs to human-set port name.</dd> 
<dt>$asante-&gt;<b>i_up()</b></dt> 
<dd>Returns reference to map of IIDs to link status. Changes the values of <b>asante_up()</b> to 'up' and 'down'.</dd> 
<dt>$asante-&gt;<b>i_speed()</b></dt> 
<dd>Speed of the link, human format.</dd>
</dl> <h3>Asante MIB</h3>
<dl> 
<dt>$asante-&gt;<b>ati_p_name()</b></dt> 
<dd>(&quot;portName&quot;)</dd> 
<dt>$asante-&gt;<b>ati_up()</b></dt> 
<dd>(&quot;linkTestLED&quot;)</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer1</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer1 for details.</p>
