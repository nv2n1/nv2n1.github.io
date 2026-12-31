---
title: "smokeping_probes_dismanping(3)"
name: "smokeping_probes_dismanping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_dismanping/"
description: "Smokeping::probes::DismanPing – DISMAN-PING-MIB Probe for SmokePing"
---

<p>Smokeping::probes::DismanPing – DISMAN-PING-MIB Probe for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +DismanPing
 offset = 50%
 pings = 15
 step = 300
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 ownerindex = smokeping
 packetsize = 56
 pinghost = pinger@router.example.com # mandatory
 pingsrc = 192.0.2.9
 # [...]
 *** Targets ***
 probe = DismanPing # if this should be the default probe
 # [...]
 + mytarget
 # probe = DismanPing # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 ownerindex = smokeping
 packetsize = 56
 pinghost = pinger@router.example.com # mandatory
 pingsrc = 192.0.2.9</code></pre><h2>DESCRIPTION</h2>
<p>Uses the DISMAN-PING-MIB to cause a remote system to send probes.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target. Note that the maximum value for DismanPing MIP is 15, which is less than the SmokePing default, so this class has its own default value. If your Database section specifies a value less than 15, you must also set it for this probe. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 15</p> <p>Default value: 15</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>ownerindex</dt> 
<dd>The SNMP OwnerIndex to use when setting up the test. When using VACM, can map to a Security Name or Group Name of the entity running the test. <p>By default this will be set to</p> <p>Example value: smokeping</p> </dd> 
<dt>packetsize</dt> 
<dd>The packetsize parameter lets you configure the packet size for the pings sent. The minimum is 8, the maximum 65507. Use the same number as with fping if you want the same packet sizes being used on the network. <p>Default value: 56</p> </dd> 
<dt>pinghost</dt> 
<dd>The (mandatory) pinghost parameter specifies the remote system which will execute the pings, as well as the SNMP community string on the device. <p>Example value: pinger@router.example.com</p> <p>This setting is mandatory.</p> </dd> 
<dt>pingsrc</dt> 
<dd>The (optional) pingsrc parameter specifies the source address to be used for pings. If specified, this parameter must identify an IP address assigned to pinghost. <p>Example value: 192.0.2.9</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Bill Fenner &lt;fenner@research.att.com&gt;, Tobi Oetiker &lt;tobi@oetiker.ch&gt;</p> <h2>NOTES</h2> <h3>MENU NAMES</h3>
<p>This probe uses the menu name of a test as part of the unique index. If the menu name is longer than 32 characters, the last 32 characters are used for the index. Collisions are *<b>not</b>* detected and simply cause one test's results to be used for all colliding names.</p> <h3>CONFIGURATION</h3>
<p>This probe requires read/write access to the pingCtlTable. It also requires read-only access to the pingResultsTable and the pingHistoryTable. The DISMAN-PING-MIB is structured such that it is possible to restrict by pingCtlOwnerIndex. This probe uses a pingCtlOwnerIndex of &quot;SP on hostname&quot; as ownerindex by default; use <b>ownerindex</b> to configure this if needed.</p> <h3>SAMPLE JUNOS CONFIGURATION</h3>
<p>This configuration permits the community &quot;pinger&quot; read-write access to the full DISMAN-PING-MIB, but only when sourced from the manager at <b>192.0.2.134</b>.</p>

<pre>    snmp {
        view pingMIB {
            oid .1.3.6.1.2.1.80 include;
        }
        community pinger {
            view pingMIB;   
            authorization read-write;
            clients {
                192.0.2.134/32;
            }
        }
    }
</pre> <h3>SAMPLE CONFIGURATIONS NOTE</h3>
<p>This configuration allows the &quot;pinger&quot; community full access to the DISMAN-PING-MIB. There is information in the description of <b>pingCtlOwnerIndex</b> in RFC 4560 (&lt;http://tools.ietf.org/html/rfc4560&gt;) about using the vacmViewTreeFamilyTable to further restrict access. The author has not tried this method.</p>
