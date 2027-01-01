---
title: "SNMP::Info::Layer3::Force10(3)"
name: "snmp-info-layer3-force10"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-force10/"
description: "SNMP::Info::Layer3::Force10 – SNMP Interface to Force10 Networks FTOS"
---

<p>SNMP::Info::Layer3::Force10 – SNMP Interface to Force10 Networks FTOS</p> <h2>AUTHOR</h2>
<p>William Bulley</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $force10 = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $force10-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Force10 Networks FTOS-based devices.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>F10-PRODUCTS-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::MAU for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP:</p>
<dl> 
<dt>$force10-&gt;<b>vendor()</b></dt> 
<dd>Returns 'force10'</dd> 
<dt>$force10-&gt;<b>model()</b></dt> 
<dd>Tries to reference $force10-&gt;<b>id()</b> to the Force10 product MIB listed above.</dd> 
<dt>$force10-&gt;<b>os()</b></dt> 
<dd>Returns 'ftos'.</dd> 
<dt>$force10-&gt;<b>os_ver()</b></dt> 
<dd>Grabs the operating system version from &quot;sysDescr&quot;</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Global Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$force10-&gt;<b>v_name()</b></dt> 
<dd>Returns the VLAN names.</dd> 
<dt>$force10-&gt;<b>i_vlan()</b></dt> 
<dd>Currently not implemented.</dd> 
<dt>$force10-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns info from <i>MAU-MIB</i></dd> 
<dt>$force10-&gt;<b>i_speed_admin()</b></dt> 
<dd>Returns info from <i>MAU-MIB</i></dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p>
