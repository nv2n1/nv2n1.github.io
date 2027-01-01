---
title: "SNMP::Info::PowerEthernet(3)"
name: "snmp-info-powerethernet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-powerethernet/"
description: "SNMP::Info::PowerEthernet – SNMP Interface to data stored in POWER-ETHERNET-MIB."
---

<p>SNMP::Info::PowerEthernet – SNMP Interface to data stored in POWER-ETHERNET-MIB.</p> <h2>AUTHOR</h2>
<p>Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $poe = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $poe-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p><i>POWER-ETHERNET-MIB</i> is used to describe PoE (IEEE 802.3af)</p>
<p>Create or use a device subclass that inherit this class. Do not use directly.</p>
<p>For debugging purposes you can call this class directly as you would SNMP::Info</p>

<pre> my $poe = new SNMP::Info::PowerEthernet (...);
</pre> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>POWER-ETHERNET-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>none.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Power Port Table</h3>
<p>Selected values from the &quot;pethPsePortTable&quot;</p>
<dl> 
<dt>$poe-&gt;<b>peth_port_admin()</b></dt> 
<dd>Administrative status: is this port permitted to deliver power? <p>&quot;pethPsePortAdminEnable&quot;</p> </dd> 
<dt>$poe-&gt;<b>peth_port_status()</b></dt> 
<dd>Current status: is this port delivering power, searching, disabled, etc? <p>&quot;pethPsePortDetectionStatus&quot;</p> </dd> 
<dt>$poe-&gt;<b>peth_port_class()</b></dt> 
<dd>Device class: if status is delivering power, this represents the 802.3af class of the device being powered. <p>&quot;pethPsePortPowerClassifications&quot;</p> </dd> 
<dt>$poe-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>A mapping function from the &quot;pethPsePortTable&quot; INDEX of module.port to an &quot;ifIndex&quot;. The default mapping ignores the module (returning undef if there are any module values greater than 1) and returns the port number, assuming that there is a 1:1 mapping. <p>This mapping is more or less left up to the device vendor to implement; the MIB gives only very weak guidance. A given device class may implement its own version of this function (e.g., see Info::CiscoPower).</p> </dd> 
<dt>$poe-&gt;<b>peth_port_neg_power()</b></dt> 
<dd>The power, in milliwatts, that has been committed to this port. This value is derived from the 802.3af class of the device being powered, but may be overridden by a subclass that has information from another source (e.g., if a different protocol, such as CDP, was used to negotiate the power level.)</dd>
</dl> <h3>Power Supply Table</h3>
<dl> 
<dt>$poe-&gt;<b>peth_power_watts()</b></dt> 
<dd>The power supply's capacity, in watts. <p>&quot;pethMainPsePower&quot;</p> </dd> 
<dt>$poe-&gt;<b>peth_power_status()</b></dt> 
<dd>The power supply's operational status. <p>&quot;pethMainPseOperStatus&quot;</p> </dd> 
<dt>$poe-&gt;<b>peth_power_consumption()</b></dt> 
<dd>How much power, in watts, this power supply has been committed to deliver. (Note: certain devices seem to supply this value in milliwatts, so be cautious interpreting it.) <p>&quot;pethMainPseConsumptionPower&quot;</p> </dd> 
<dt>$poe-&gt;<b>peth_power_threshold()</b></dt> 
<dd>The threshold (in percent) of consumption required to raise an alarm. <p>&quot;pethMainPseUsageThreshold&quot;</p> </dd>
</dl>
