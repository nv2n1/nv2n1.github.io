---
title: "SNMP::Info::Layer2::N2270(3)"
name: "snmp-info-layer2-n2270"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-n2270/"
description: "SNMP::Info::Layer2::N2270 – SNMP Interface to Nortel 2270 Series Wireless Switch"
---

<p>SNMP::Info::Layer2::N2270 – SNMP Interface to Nortel 2270 Series Wireless Switch</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    #Let SNMP::Info determine the correct subclass for you.
    my $n2270 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $n2270-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Nortel 2270 Series Wireless Switch through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 
 
<dt>SNMP::Info::SONMP</dt> 
 
<dt>SNMP::Info::Airespace</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::SONMP for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::Airespace for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$n2270-&gt;<b>vendor()</b></dt> 
<dd>Returns 'nortel'</dd> 
<dt>$n2270-&gt;<b>os()</b></dt> 
<dd>Returns 'nortel'</dd> 
<dt>$n2270-&gt;<b>model()</b></dt> 
<dd>Cross references $bayhub-&gt;<b>id()</b> to the <i>SYNOPTICS-ROOT-MIB</i> and returns the results. <p>Removes &quot;sreg-WLANSecuritySwitch&quot; from the model name</p> </dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$bayhub-&gt;<b>index_factor()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Number representing the number of ports reserved per slot within the device MIB. Returns 256.</dd> 
<dt>$bayhub-&gt;<b>slot_offset()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Offset if slot numbering does not start at 0. Returns 0.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Global Methods imported from SNMP::Info::SONMP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::SONMP for details.</p> <h3>Global Methods imported from SNMP::Info::Airespace</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Airespace for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>None</dt> 

</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Table Methods imported from SNMP::Info::SONMP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::SONMP for details.</p> <h3>Table Methods imported from SNMP::Info::Airespace</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Airespace for details.</p>
