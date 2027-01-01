---
title: "SNMP::Info::CiscoQOS(3)"
name: "snmp-info-ciscoqos"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscoqos/"
description: "SNMP::Info::CiscoQOS – SNMP Interface to Cisco's Quality of Service MIBs"
---

<p>SNMP::Info::CiscoQOS – SNMP Interface to Cisco's Quality of Service MIBs</p> <h2>AUTHOR</h2>
<p>Alexander Hartmaier</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $qos = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $qos-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::CiscoQOS is a subclass of SNMP::Info that provides information about a cisco device's QoS config.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-CLASS-BASED-QOS-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<dl> 
<dt>none</dt> 

</dl> <h2>TABLE METHODS</h2> <h3>Service Policy Table (&quot;cbQosServicePolicyTable&quot;)</h3>
<p>This table describes the interfaces/media types and the policy map that are attached to it.</p>
<dl> 
<dt>$qos-&gt;<b>qos_i_index()</b></dt> 
<dd>(&quot;cbQosIfIndex&quot;)</dd> 
<dt>$qos-&gt;<b>qos_i_type()</b></dt> 
<dd>(&quot;cbQosIfType&quot;)</dd> 
<dt>$qos-&gt;<b>qos_pol_direction()</b></dt> 
<dd>(&quot;cbQosPolicyDirection&quot;)</dd>
</dl> <h3>Class Map Objects Table (&quot;cbQosObjectsTable&quot;)</h3>
<dl> 
<dt>$qos-&gt;<b>qos_obj_index()</b></dt> 
<dd>(&quot;cbQosConfigIndex&quot;)</dd> 
<dt>$qos-&gt;<b>qos_obj_type()</b></dt> 
<dd>(&quot;cbQosObjectsType&quot;)</dd> 
<dt>$qos-&gt;<b>qos_obj_parent()</b></dt> 
<dd>(&quot;cbQosParentObjectsIndex&quot;)</dd>
</dl> <h3>Class Map Configuration Table (&quot;cbQosCMCfgTable&quot;)</h3>
<dl> 
<dt>$qos-&gt;<b>qos_cm_name()</b></dt> 
<dd>(&quot;cbQosCMName&quot;)</dd> 
<dt>$qos-&gt;<b>qos_cm_desc()</b></dt> 
<dd>(&quot;cbQosCMDesc&quot;)</dd> 
<dt>$qos-&gt;<b>qos_cm_info()</b></dt> 
<dd>(&quot;cbQosCMInfo&quot;)</dd>
</dl> <h3>Class Map Stats Table (&quot;cbQosCMStatsTable&quot;)</h3>
<dl> 
<dt>$qos-&gt;<b>qos_octet_pre()</b></dt> 
<dd>(&quot;cbQosCMPrePolicyByte&quot;)</dd> 
<dt>$qos-&gt;<b>qos_octet_post()</b></dt> 
<dd>(&quot;cbQosCMPostPolicyByte&quot;)</dd>
</dl> <h3>Queueing Configuration Table (&quot;cbQosQueueingCfgTable&quot;)</h3>
<dl> 
<dt>$qos-&gt;<b>qos_queueingcfg_bw()</b></dt> 
<dd>(&quot;cbQosQueueingCfgBandwidth&quot;)</dd> 
<dt>$qos-&gt;<b>qos_queueingcfg_bw_units()</b></dt> 
<dd>(&quot;cbQosQueueingCfgBandwidthUnits&quot;)</dd>
</dl>
