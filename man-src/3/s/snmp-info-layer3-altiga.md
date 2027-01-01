---
title: "SNMP::Info::Layer3::Altiga(3)"
name: "snmp-info-layer3-altiga"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-altiga/"
description: "SNMP::Info::Layer3::Altiga – SNMP Interface to Cisco (formerly Altiga) VPN concentrators"
---

<p>SNMP::Info::Layer3::Altiga – SNMP Interface to Cisco (formerly Altiga) VPN concentrators</p> <h2>AUTHOR</h2>
<p>Jeroen van Ingen Schenau</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $altiga = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'my_vpn_host',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $altiga-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Cisco (formerly Altiga) VPN concentrators</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ALTIGA-VERSION-STATS-MIB</i></dt> 
 
<dt><i>ALTIGA-SESSION-STATS-MIB</i></dt> 
 
<dt><i>ALTIGA-HARDWARE-STATS-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>Class Variables (options)</h2>
<dl> 
<dt>$SNMP::Info::Layer3::Altiga::int_include_vpn</dt> 
<dd>Variable to modify behavior of &quot;interfaces&quot; subroutine.  <pre>  * When set to 0, &quot;interfaces&quot; returns only fixed interfaces from the IF-MIB,
  * When set to 1, &quot;interfaces&quot; returns fixed interfaces from IF-MIB and
    LAN-to-LAN tunnels from ALTIGA-SESSION-MIB (default)
    </pre> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$altiga-&gt;<b>vendor()</b></dt> 
<dd>Returns 'altiga'</dd> 
<dt>$altiga-&gt;<b>os()</b></dt> 
<dd>Returns 'altiga'</dd> 
<dt>$altiga-&gt;<b>os_ver()</b></dt> 
<dd>Tries to determine OS version from the &quot;sysDescr.0&quot; field. Returns version or &quot;sysDescr.0&quot;</dd> 
<dt>$altiga-&gt;<b>fan()</b></dt> 
<dd>Combines results from &quot;fan1_alarm&quot;, &quot;fan2_alarm&quot;, and &quot;fam3_alarm&quot; methods.</dd> 
<dt>$altiga-&gt;<b>ps1_status()</b></dt> 
<dd>Combines &quot;ps1_3v_alarm&quot; and &quot;ps1_5v_alarm&quot; methods.</dd> 
<dt>$altiga-&gt;<b>ps2_status()</b></dt> 
<dd>Combines &quot;ps2_3v_alarm&quot; and &quot;ps2_5v_alarm&quot; methods.</dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$altiga-&gt;<b>interfaces()</b></dt> 
<dd>This method overrides the <b>interfaces()</b> method inherited from SNMP::Info. It provides a mapping between the Interface Table Index (iid) and the physical port name, adding a port number to the port name to prevent duplicate names.</dd> 
<dt>$altiga-&gt;<b>i_lastchange()</b></dt> 
<dd>Filters out the results depending on the value of $SNMP::Info::Layer3::Altiga::int_include_vpn</dd> 
<dt>$altiga-&gt;<b>i_type()</b></dt> 
<dd>Filters out the results depending on the value of $SNMP::Info::Layer3::Altiga::int_include_vpn</dd>
</dl> <h2>MUNGES</h2>
<dl> 
<dt><b>munge_alarm()</b></dt> 
<dd>Changes &quot;true&quot; and &quot;false&quot; to &quot;FAIL&quot;, &quot;OK&quot;, and &quot;(n/a)&quot;.</dd>
</dl>
