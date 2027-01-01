---
title: "SNMP::Info::Layer1::Cyclades(3)"
name: "snmp-info-layer1-cyclades"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer1-cyclades/"
description: "SNMP::Info::Layer1::Cyclades – SNMP Interface to Cyclades/Avocent terminal servers"
---

<p>SNMP::Info::Layer1::Cyclades – SNMP Interface to Cyclades/Avocent terminal servers</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    #Let SNMP::Info determine the correct subclass for you.
    my $cyclades = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $cyclades-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Cyclades/Avocent device through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer1</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ACS-MIB</i></dt> 
 
<dt><i>ACS6000-MIB</i></dt> 
 
<dt><i>CYCLADES-ACS-SYS-MIB</i></dt> 
 
<dt><i>CYCLADES-ACS-CONF-MIB</i></dt> 
 
<dt><i>CYCLADES-ACS-INFO-MIB</i></dt> 
 
<dt><i>CYCLADES-ACS5K-SYS-MIB</i></dt> 
 
<dt><i>CYCLADES-ACS5K-CONF-MIB</i></dt> 
 
<dt><i>CYCLADES-ACS5K-INFO-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer1 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$cyclades-&gt;<b>os_ver()</b></dt> 
<dd>(&quot;acsFirmwareVersion&quot;), (&quot;cyACS5Kversion&quot;), or (&quot;cyACSversion&quot;)</dd> 
<dt>$cyclades-&gt;<b>serial()</b></dt> 
<dd>(&quot;acsSerialNumber&quot;), (&quot;cyACS5KDevId&quot;), or (&quot;cyACSDevId&quot;)</dd> 
<dt>$cyclades-&gt;<b>root_ip()</b></dt> 
<dd>(&quot;cyEthIPaddr&quot;)</dd> 
<dt>$cyclades-&gt;<b>ps1_status()</b></dt> 
<dd>(&quot;acsPowerSupplyStatePw1&quot;), (&quot;cyACS5KPw1&quot;), or (&quot;cyACSPw1&quot;)</dd> 
<dt>$cyclades-&gt;<b>ps2_status()</b></dt> 
<dd>(&quot;acsPowerSupplyStatePw2&quot;), (&quot;cyACS5KPw2&quot;), or (&quot;cyACSPw2&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$cyclades-&gt;<b>layers()</b></dt> 
<dd>Returns 01000001. These devices don't have a FDB and we probably don't want to poll for an ARP cache so turn off reported Layer 2 and Layer 3.</dd> 
<dt>$cyclades-&gt;<b>vendor()</b></dt> 
<dd>Returns 'vertiv'</dd> 
<dt>$cyclades-&gt;<b>os()</b></dt> 
<dd>Returns 'avocent'</dd> 
<dt>$cyclades-&gt;<b>model()</b></dt> 
<dd>Returns lower case (&quot;cyACSpname&quot;) or (&quot;acsProductModel&quot;) if it exists otherwise tries to reference $cyclades-&gt;<b>id()</b> to one of the MIBs listed above</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer1</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer1 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$cyclades-&gt;<b>i_index()</b></dt> 
<dd>Returns reference to map of IIDs to Interface index. <p>Extended to include serial ports. Serial ports are indexed with the alternative labeling system for the serial port, either the listening socket port &quot;cySPortSocketPort&quot; or &quot;acsSerialPortTableDeviceName&quot; name to avoid conflicts with &quot;ifIndex&quot;.</p> </dd> 
<dt>$cyclades-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to physical ports. Extended to include serial ports, &quot;acsSerialPortTableDeviceName&quot; or &quot;cyISPortTty&quot;.</dd> 
<dt>$cyclades-&gt;<b>i_speed()</b></dt> 
<dd>Returns interface speed. Extended to include serial ports, &quot;acsSerialPortTableComSpeed&quot; or &quot;cyISPortSpeed&quot;.</dd> 
<dt>$cyclades-&gt;<b>i_up()</b></dt> 
<dd>Returns link status for each port. Extended to include serial ports, &quot;acsSerialPortTableSignalStateDCD&quot; or &quot;cyISPortSigCD&quot;.</dd> 
<dt>$cyclades-&gt;<b>i_description()</b></dt> 
<dd>Returns description of each port. Extended to include serial ports, &quot;acsSerialPortTableName&quot; or &quot;cyISPortName&quot;.</dd> 
<dt>$cyclades-&gt;<b>i_name()</b></dt> 
<dd>Returns name of each port. Extended to include serial ports, &quot;acsSerialPortTableName&quot; or &quot;cyISPortName&quot;.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer1</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer1 for details.</p>
