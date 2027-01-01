---
title: "SNMP::Info::Layer2::Sixnet(3)"
name: "snmp-info-layer2-sixnet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-sixnet/"
description: "SNMP::Info::Layer2::Sixnet – SNMP Interface to Sixnet industrial switches"
---

<p>SNMP::Info::Layer2::Sixnet – SNMP Interface to Sixnet industrial switches</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    my $sixnet = new SNMP::Info(
              AutoSpecify =&gt; 1,
              Debug       =&gt; 1,
              DestHost    =&gt; 'myswitch',
              Community   =&gt; 'public',
              Version     =&gt; 2
            )
    or die "Can't connect to DestHost.\n";
    my $class = $sixnet-&gt;class();
    print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::Layer2::Sixnet is a subclass of SNMP::Info that provides an interface to Sixnet industrial switches.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>SIXNET-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$sixnet-&gt;<b>vendor()</b></dt> 
<dd>Returns 'sixnet'</dd> 
<dt>$sixnet-&gt;<b>os()</b></dt> 
<dd>Returns 'sixnet'</dd> 
<dt>$sixnet-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version returned by &quot;firmwareRevision&quot;</dd> 
<dt>$sixnet-&gt;<b>model()</b></dt> 
<dd>Returns model type. Returns &quot;sxid&quot; if it exists, otherwise cross references $sixnet-&gt;<b>id()</b> with the <i>SIXNET-MIB</i>.</dd> 
<dt>$sixnet-&gt;<b>ps1_status()</b></dt> 
<dd>(&quot;p1status&quot;)</dd> 
<dt>$sixnet-&gt;<b>ps2_status()</b></dt> 
<dd>(&quot;p2status&quot;)</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
