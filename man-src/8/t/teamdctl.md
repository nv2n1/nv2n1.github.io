---
title: "teamdctl(8)"
name: "teamdctl"
section: "8"
letter: "t"
url: "/docs/linux/man/8-teamdctl/"
description: "teamdctl – team daemon control tool"
---

<p>teamdctl – team daemon control tool</p> <h2>SYNOPSIS</h2>
<pre><code>teamdctl [options] team_device command [command_args...]
teamdctl -h</code></pre><h2>DESCRIPTION</h2>
<p>teamdctl is a tool that allows a user to interact with a running teamd instance. It defaults to using Unix Domain Sockets, but will fall back to using the D-Bus API, to ensure reliable operation in all environments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print help text to console and exit.</dd> 
<dt><b>-v, --verbosity</b></dt> 
<dd>Increase output verbosity.</dd> 
<dt><b>-o, --oneline</b></dt> 
<dd>Force output to one line if possible.</dd> 
<dt><b>-D, --force-dbus</b></dt> 
<dd>Force to use D-Bus interface.</dd> 
<dt><b>-Z </b><i>address</i><b>, --force-zmq </b><i>address</i></dt> 
<dd>Force to use ZMQ interface. Possible address formats are &quot;tcp://ip:port&quot;, &quot;ipc://path&quot; and others. Detailed description of ZMQ library is in page http://zguide.zeromq.org/page:all.</dd> 
<dt><b>-U, --force-usock</b></dt> 
<dd>Force to use UNIX domain socket interface. This is the default behavior.</dd>
</dl> <h2>COMMAND</h2>
<dl> 
<dt><b>config dump</b></dt> 
<dd>Dumps teamd JSON config.</dd> 
<dt><b>config dump noports</b></dt> 
<dd>Dumps teamd JSON configuration without &quot;ports&quot; section included.</dd> 
<dt><b>config dump actual</b></dt> 
<dd>Dumps teamd actual JSON configuration. It includes ports which are currently present.</dd> 
<dt><b>state dump | state</b></dt> 
<dd>Dumps teamd JSON state document.</dd> 
<dt><b>state view</b></dt> 
<dd>Prints out state of teamd parsed from JSON state document.</dd> 
<dt><b>state item get </b><i>state_item_path</i></dt> 
<dd>Finds state item in JSON state document and returns its value. <p>If PORTIFNAME in state_item_path has any sensitive character, use double quotation marks to escape it, like: ports.&quot;eth1.1&quot;.link_watches.up. To process state_item_path of 'state item set' is the same as here.</p> </dd> 
<dt><b>state item set </b><i>state_item_path value</i></dt> 
<dd>Finds state item in JSON state document and sets its value by value parameter. This is available only for a limited number of paths:</dd>
</dl> <p><b>setup.debug_level </b>— User can set debug level. Higher level is more verbose.</p>
<p><b>ports.PORTIFNAME.runner.aggregator.selected </b>— This is available for lacp runner. User can manually select the aggregator.</p>
<p><b>runner.active_port </b>— This is available for activebackup runner. User can manually select the active port.</p> <dl> 
<dt><b>port add </b><i>portdev</i></dt> 
<dd>Takes port device name as argument. Adds port device into team.</dd> 
<dt><b>port remove </b><i>portdev</i></dt> 
<dd>Takes port device name as argument. Removes port device from team.</dd> 
<dt><b>port present </b><i>portdev</i></dt> 
<dd>Takes port device name as argument. Checks if the port device is present in team.</dd> 
<dt><b>port config update </b><i>portdev portconfig-string</i></dt> 
<dd>Takes port device name as the first argument and JSON format configuration string as the second argument. Updates port device configuration.</dd> 
<dt><b>port config dump </b><i>portdev</i></dt> 
<dd>Takes port device name as the first argument. Dumps port device JSON configuration to standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-teamd/">teamd</a></b>(8), <b><a href="/docs/linux/man/8-teamnl/">teamnl</a></b>(8), <b><a href="/docs/linux/man/5-teamd-conf/">teamd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Jiri Pirko is the original author and current maintainer of libteam.</p>
