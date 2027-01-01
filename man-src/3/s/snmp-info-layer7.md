---
title: "SNMP::Info::Layer7(3)"
name: "snmp-info-layer7"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7/"
description: "SNMP::Info::Layer7 – SNMP Interface to network devices serving Layer7 only."
---

<p>SNMP::Info::Layer7 – SNMP Interface to network devices serving Layer7 only.</p> <h2>AUTHOR</h2>
<p>Jeroen van Ingen</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $l7 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $l7-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";
 # Let's get some basic Port information
 my $interfaces = $l7-&gt;interfaces();
 my $i_up       = $l7-&gt;i_up();
 my $i_speed    = $l7-&gt;i_speed();
 foreach my $iid (keys %$interfaces) {
    my $port  = $interfaces-&gt;{$iid};
    my $up    = $i_up-&gt;{$iid};
    my $speed = $i_speed-&gt;{$iid}
    print "Port $port is $up. Port runs at $speed.\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class is usually used as a superclass for more specific device classes listed under SNMP::Info::Layer7::* Please read all docs under SNMP::Info first.</p>
<p>Provides abstraction to the configuration information obtainable from a Layer7 device through SNMP. Information is stored in a number of MIBs.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $l7 = new SNMP::Info::Layer7(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>None</dt> 

</dl>
<p>MIBs required for &quot;REQUIREMENTS&quot; in SNMP::Info</p>
<p>See &quot;REQUIREMENTS&quot; in SNMP::Info for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$l7-&gt;<b>model()</b></dt> 
<dd>Cross references $l7-&gt;<b>id()</b> with product IDs.</dd> 
<dt>$l7-&gt;<b>vendor()</b></dt> 
<dd>Tries to discover the vendor by looking up the enterprise number in &quot;sysObjectID&quot;.</dd>
</dl> <h3>Global Methods imported from SNMP::Info</h3>
<p>See documentation in &quot;USAGE&quot; in SNMP::Info for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$l7-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port.</dd>
</dl> <h3>Table Methods imported from SNMP::Info</h3>
<p>See documentation in &quot;USAGE&quot; in SNMP::Info for details.</p>
