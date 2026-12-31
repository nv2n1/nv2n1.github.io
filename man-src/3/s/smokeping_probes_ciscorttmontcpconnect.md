---
title: "smokeping_probes_ciscorttmontcpconnect(3)"
name: "smokeping_probes_ciscorttmontcpconnect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_ciscorttmontcpconnect/"
description: "Smokeping::probes::CiscoRTTMonTcpConnect – Probe for SmokePing"
---

<p>Smokeping::probes::CiscoRTTMonTcpConnect – Probe for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +CiscoRTTMonTcpConnect
 forks = 5
 offset = 50%
 step = 300
 timeout = 15
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 ioshost = RTTcommunity@Myrouter.foobar.com.au # mandatory
 iosint = 10.33.22.11
 pings = 5
 port = 80
 timeout = 15
 tos = 160
 # [...]
 *** Targets ***
 probe = CiscoRTTMonTcpConnect # if this should be the default probe
 # [...]
 + mytarget
 # probe = CiscoRTTMonTcpConnect # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement
 ioshost = RTTcommunity@Myrouter.foobar.com.au # mandatory
 iosint = 10.33.22.11
 pings = 5
 port = 80
 timeout = 15
 tos = 160</code></pre><h2>DESCRIPTION</h2>
<p>A probe for smokeping, which uses the ciscoRttMon MIB functionality (&quot;Service Assurance Agent&quot;, &quot;SAA&quot;) of Cisco IOS to measure TCP connect times between a Cisco router and a TCP server. The measured value is the time is the time to establish a TCP session, i.e. the time between the initial &quot;SYN&quot; TCP packet of the router and the &quot;SYN ACK&quot; packet of the host. The router terminates the TCP session immediately after the reception of &quot;SYN ACK&quot; with a &quot;FIN&quot; packet.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>forks</dt> 
<dd>Run this many concurrent processes at maximum <p>Example value: 5</p> <p>Default value: 5</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd> 
<dt>timeout</dt> 
<dd>How long a single 'ping' takes at maximum <p>Example value: 15</p> <p>Default value: 5</p> </dd>
</dl>
<p>Supported target-specific variables:</p>
<dl> 
<dt>/^influx_.+/</dt> 
<dd>This is a tag that will be sent to influxdb and has no impact on the probe measurement. The tag name will be sent without the &quot;influx_&quot; prefix, which will be replaced with &quot;tag_&quot; instead. Tags can be used for filtering. <p>Example value: influx_location = In the basement</p> </dd> 
<dt>ioshost</dt> 
<dd>The (mandatory) ioshost parameter specifies the Cisco router, which will establish the TCP connections as well as the SNMP community string on the router. <p>Example value: RTTcommunity@Myrouter.foobar.com.au</p> <p>This setting is mandatory.</p> </dd> 
<dt>iosint</dt> 
<dd>The (optional) iosint parameter is the source address for the TCP connections. This should be one of the active (!) IP addresses of the router to get results. IOS looks up the target host address in the forwarding table and then uses the interface(s) listed there to send the TCP packets. By default IOS uses the (primary) IP address on the sending interface as source address for a connection. <p>Example value: 10.33.22.11</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 5</p> </dd> 
<dt>port</dt> 
<dd>The (optional) port parameter lets you configure the destination TCP port on the host. The default is the http port 80. <p>Default value: 80</p> </dd> 
<dt>timeout</dt> 
<dd>How long a single RTTMon TcpConnect 'ping' take at maximum plus 10 seconds to spare. Since we control our own timeout the only purpose of this is to not have us killed by the ping method from basefork. <p>Example value: 15</p> <p>Default value: 15</p> </dd> 
<dt>tos</dt> 
<dd>The (optional) tos parameter specifies the value of the ToS byte in the IP header of the packets from the router. Multiply DSCP values times 4 and Precedence values times 32 to calculate the ToS values to configure, e.g. ToS 160 corresponds to a DSCP value 40 and a Precedence value of 5. Please note that this will not influence the ToS value in the packets sent by the the host. <p>Example value: 160</p> <p>Default value: 0</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Joerg.Kummer at Roche.com</p> <h2>NOTES</h2> <h3>IOS VERSIONS</h3>
<p>This probe only works with Cisco IOS 12.0(3)T or higher. It is recommended to test it on less critical routers first.</p> <h3>INSTALLATION</h3>
<p>To install this probe copy ciscoRttMonMIB.pm to ($SMOKEPINGINSTALLDIR)/Smokeping/lib and CiscoRTTMonTcpConnect.pm to ($SMOKEPINGINSTALLDIR)/lib/Smokeping/probes. V0.97 or higher of Simon Leinen's SNMP_Session.pm is required.</p>
<p>The router(s) must be configured to allow read/write SNMP access. Sufficient is:</p>

<pre>        snmp-server community RTTCommunity RW
</pre>
<p>If you want to be a bit more restrictive with SNMP write access to the router, then consider configuring something like this</p>

<pre>        access-list 2 permit 10.37.3.5
        snmp-server view RttMon ciscoRttMonMIB included
        snmp-server community RTTCommunity view RttMon RW 2
</pre>
<p>The above configuration grants SNMP read-write only to 10.37.3.5 (the smokeping host) and only to the ciscoRttMon MIB tree. The probe does not need access to SNMP variables outside the RttMon tree.</p> <h2>BUGS</h2>
<p>The probe establishes unnecessary connections, i.e. more than configured in the &quot;pings&quot; variable, because the RTTMon MIB only allows to set a total time for all connections in one measurement run (one &quot;life&quot;). Currently the probe sets the life duration to &quot;pings&quot;*5+3 seconds (5 secs is the timeout value hardcoded into this probe).</p> <h2>SEE ALSO</h2>
<p>&lt;http://oss.oetiker.ch/smokeping/&gt;</p>
<p>&lt;http://www.switch.ch/misc/leinen/snmp/perl/&gt;</p>
<p>The best source for background info on SAA is Cisco's documentation on &lt;http://www.cisco.com&gt; and the CISCO-RTTMON-MIB documentation, which is available at: &lt;ftp://ftp.cisco.com/pub/mibs/v2/CISCO-RTTMON-MIB.my&gt;</p>
