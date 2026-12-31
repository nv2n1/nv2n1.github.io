---
title: "smokeping_probes_remotefping(3)"
name: "smokeping_probes_remotefping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smokeping_probes_remotefping/"
description: "Smokeping::probes::RemoteFPing – Remote FPing Probe for SmokePing"
---

<p>Smokeping::probes::RemoteFPing – Remote FPing Probe for SmokePing</p> <h2>SYNOPSIS</h2>
<pre><code> *** Probes ***
 +RemoteFPing
 binary = /usr/bin/ssh # mandatory
 blazemode = true
 hostinterval = 1.5
 interface = eth0
 mininterval = 0.001
 offset = 50%
 packetsize = 5000
 pings = 20
 protocol = 4
 rbinary = /usr/bin/fping # mandatory
 rhost = my.pinger.host # mandatory
 rport = 22
 ruser = foo
 sourceaddress = 192.168.0.1
 step = 300
 timeout = 1.5
 tos = 0x20
 usestdout = true
 # The following variables can be overridden in each target section
 /^influx_.+/ = influx_location = In the basement
 # [...]
 *** Targets ***
 probe = RemoteFPing # if this should be the default probe
 # [...]
 + mytarget
 # probe = RemoteFPing # if the default probe is something else
 host = my.host
 /^influx_.+/ = influx_location = In the basement</code></pre><h2>DESCRIPTION</h2>
<p>Integrates the remote execution of FPing via ssh/rsh into smokeping. The variable <b>binary</b> must point to your copy of the ssh/rsh program. The variable <b>rbinary</b> must point to your copy of the fping program at the remote end.</p> <h2>VARIABLES</h2>
<p>Supported probe-specific variables:</p>
<dl> 
<dt>binary</dt> 
<dd>This variable specifies the path of the remote shell program (usually ssh, rsh or remsh). Any other script or binary that can be called as <p>binary [ -l ruser ] [ -p rport ] rhost rbinary</p> <p>may be used.</p> <p>Example value: /usr/bin/ssh</p> <p>This setting is mandatory.</p> </dd> 
<dt>blazemode</dt> 
<dd>Send an extra ping and then discard the first answer since the first is bound to be an outlier. <p>Example value: true</p> </dd> 
<dt>hostinterval</dt> 
<dd>The fping &quot;-p&quot; parameter, but in (possibly fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. From <b>fping</b>(1): <p>This parameter sets the time that fping waits between successive packets to an individual target.</p> <p>Example value: 1.5</p> </dd> 
<dt>interface</dt> 
<dd>The name of the network interface to perform the ping on. <p>Example value: eth0</p> </dd> 
<dt>mininterval</dt> 
<dd>The fping &quot;-i&quot; parameter, but in (probably fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. From <b>fping</b>(1): <p>The minimum amount of time between sending a ping packet to any target.</p> <p>Example value: 0.001</p> <p>Default value: 0.01</p> </dd> 
<dt>offset</dt> 
<dd>If you run many probes concurrently you may want to prevent them from hitting your network all at the same time. Using the probe-specific offset parameter you can change the point in time when each probe will be run. Offset is specified in % of total interval, or alternatively as 'random', and the offset from the 'General' section is used if nothing is specified here. Note that this does NOT influence the rrds itself, it is just a matter of when data acquisition is initiated. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 50%</p> </dd> 
<dt>packetsize</dt> 
<dd>The ping packet size (in the range of 12-64000 bytes). <p>Example value: 5000</p> </dd> 
<dt>pings</dt> 
<dd>How many pings should be sent to each target, if different from the global value specified in the Database section. Note that the number of pings in the RRD files is fixed when they are originally generated, and if you change this parameter afterwards, you'll have to delete the old RRD files or somehow convert them. <p>Example value: 20</p> </dd> 
<dt>protocol</dt> 
<dd>Choose if the ping should use IPv4 or IPv6. <p>Example value: 4</p> </dd> 
<dt>rbinary</dt> 
<dd>The location of your fping binary. <p>Example value: /usr/bin/fping</p> <p>This setting is mandatory.</p> </dd> 
<dt>rhost</dt> 
<dd>The <b>rhost</b> option specifies the remote device from where fping will be launched. <p>Example value: my.pinger.host</p> <p>This setting is mandatory.</p> </dd> 
<dt>rport</dt> 
<dd>The (optional) <b>rport</b> option allows you to specify the port of the remote host. <p>Example value: 22</p> </dd> 
<dt>ruser</dt> 
<dd>The (optional) <b>ruser</b> option allows you to specify the remote user, if different from the one running the smokeping daemon. <p>Example value: foo</p> </dd> 
<dt>sourceaddress</dt> 
<dd>The fping &quot;-S&quot; parameter . From <b>fping</b>(1): <p>Set source address.</p> <p>Example value: 192.168.0.1</p> </dd> 
<dt>step</dt> 
<dd>Duration of the base interval that this probe should use, if different from the one specified in the 'Database' section. Note that the step in the RRD files is fixed when they are originally generated, and if you change the step parameter afterwards, you'll have to delete the old RRD files or somehow convert them. (This variable is only applicable if the variable 'concurrentprobes' is set in the 'General' section.) <p>Example value: 300</p> </dd> 
<dt>timeout</dt> 
<dd>The fping &quot;-t&quot; parameter, but in (possibly fractional) seconds rather than milliseconds, for consistency with other Smokeping probes. Note that as Smokeping uses the fping 'counting' mode (-C), this apparently only affects the last ping. <p>Example value: 1.5</p> </dd> 
<dt>tos</dt> 
<dd>Set the type of service (TOS) of outgoing ICMP packets. You need at laeast fping-2.4b2_to3-ipv6 for this to work. Find a copy on www.smokeping.org/pub. <p>Example value: 0x20</p> </dd> 
<dt>usestdout</dt> 
<dd>Listen for FPing output on stdout instead of stderr ... (version 3.3+ sends its statistics on stdout). <p>Example value: true</p> </dd>
</dl> <h2>AUTHORS</h2>
<pre> Luis F Balbinot &lt;hades@inf.ufrgs.br&gt;
 Niko Tyni &lt;ntyni@iki.fi&gt;
 derived from Smokeping::probes::FPing by
 Tobias Oetiker &lt;tobi@oetiker.ch&gt;
</pre> <h2>NOTES</h2>
<p>It is important to make sure that you can access the remote machine without a password prompt, otherwise this probe will not work properly. To test just try something like this:</p>

<pre>    $ ssh foo@HostA.foobar.com fping HostB.barfoo.com
</pre>
<p>The next thing you see must be fping's output.</p>
<p>The <b>rhost</b>, <b>ruser</b>, <b>rport</b> and <b>rbinary</b> variables used to be configured in the Targets section of the first target or its parents They were moved to the Probes section, because the variables aren't really target-specific (all the targets are measured with the same parameters). The Targets sections aren't recognized anymore.</p> <h2>BUGS</h2>
<p>This functionality should be in a generic 'remote execution' module so that it could be used for the other probes too.</p>
