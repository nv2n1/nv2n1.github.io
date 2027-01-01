---
title: "SNMP::Info::Layer3::Cambium(3)"
name: "snmp-info-layer3-cambium"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-cambium/"
description: "SNMP::Info::Layer3::Cambium – SNMP Interface to Cambium devices"
---

<p>SNMP::Info::Layer3::Cambium – SNMP Interface to Cambium devices</p> <h2>AUTHORS</h2>
<p>Christian Ramseyer and Netdisco Contributors</p> <h2>SYNOPSIS</h2>
<pre><code>    # Let SNMP::Info determine the correct subclass for you.
    my $self = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class      = $self-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Cambium devices (ePMP/cnPilot).</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CAMBIUM-PMP80211-MIB</i></dt> 
 
<dt><i>CAMBIUM-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$self-&gt;<b>os()</b></dt> 
<dd>Returns 'Cambium'.</dd> 
<dt>$self-&gt;<b>os_ver()</b></dt> 
<dd>Returns the value from &quot;cambiumCurrentSWInfo&quot;.</dd> 
<dt>$self-&gt;<b>vendor()</b></dt> 
<dd>Returns 'Cambium Networks'.</dd> 
<dt>$self-&gt;<b>model()</b></dt> 
<dd>Returns the value from &quot;cambiumHWInfo&quot; if present; otherwise falls back to the resolved &quot;sysObjectID&quot;. Known SKU values are returned as human-readable model strings. If available, the terminal symbolic token from &quot;sysObjectID&quot; is appended (for example &quot;ePMPxorn19rip67row&quot;).</dd> 
<dt>$self-&gt;<b>mac()</b></dt> 
<dd>Returns &quot;cambiumLANMACAddress&quot; if present, otherwise falls back to the default Layer3 MAC.</dd> 
<dt>$self-&gt;<b>name()</b></dt> 
<dd>Returns &quot;cambiumEffectiveDeviceName&quot; if present, otherwise falls back to the default Layer3 name.</dd> 
<dt>$self-&gt;<b>serial()</b></dt> 
<dd>Returns a string composed of &quot;cambiumEPMPMSN&quot; and &quot;cambiumESN&quot; separated by a space when both are present. If only one of these is available, returns that value. If neither is present, falls back to the default Layer3 serial.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
