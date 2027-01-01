---
title: "SNMP::Info::Layer7::HWGroup(3)"
name: "snmp-info-layer7-hwgroup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7-hwgroup/"
description: "SNMP::Info::Layer7::HWGroup – SNMP Interface to HW Group devices"
---

<p>SNMP::Info::Layer7::HWGroup – SNMP Interface to HW Group devices</p> <h2>AUTHOR</h2>
<p>Netdisco Developers</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $hwgroup = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myhub',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $hwgroup-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to information obtainable from an HW Group device through SNMP. See inherited classes' documentation for inherited methods.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer7</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>HWG-STE-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer7 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<p>#=head2 Overrides # #=over # #=item $hwgroup-&gt;<b>vendor()</b> # #Returns 'hwgroup' # #=item $hwgroup-&gt;<b>os()</b> # #Returns 'hwgroup' # #=item $hwgroup-&gt;<b>os_ver()</b> # #(&quot;lgpAgentDeviceFirmwareVersion.1&quot;) # #=item $hwgroup-&gt;<b>model()</b> # #(&quot;lgpAgentDeviceModel.1&quot;) # #=item $hwgroup-&gt;<b>serial()</b> # #(&quot;lgpAgentDeviceSerialNumber.1&quot;) # #=back</p> <h3>Globals imported from SNMP::Info::Layer7</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer7 for details.</p> <h2>TABLE METHODS</h2> <h3>Table Methods imported from SNMP::Info::Layer7</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer7 for details.</p>
