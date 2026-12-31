---
title: "teamnl(8)"
name: "teamnl"
section: "8"
letter: "t"
url: "/docs/linux/man/8-teamnl/"
description: "teamnl – team network device Netlink interface tool"
---

<p>teamnl – team network device Netlink interface tool</p> <h2>SYNOPSIS</h2>
<pre><code>teamnl [-p port_name] [-a array_index] team_device command [command_args...]
teamnl -h</code></pre><h2>DESCRIPTION</h2>
<p>teamnl is a tool enabling interaction with a team device via the team driver Netlink interface. This tools serves mainly for debugging purposes. Note that it makes no sense to use this tool to change options on team device controlled by a teamd instance.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print help text to console and exit.</dd> 
<dt><b>-p </b><i>ifname</i><b>, --port_name </b><i>ifname</i></dt> 
<dd>Select per-port option of provided interface name.</dd> 
<dt><b>-a </b><i>index</i><b>, --array_index </b><i>index</i></dt> 
<dd>Select array option of provided array index.</dd>
</dl> <h2>COMMAND</h2>
<dl> 
<dt><b>ports</b></dt> 
<dd>Dumps team ports.</dd> 
<dt><b>option</b></dt> 
<dd>Dumps team options.</dd> 
<dt><b>getoption </b><i>opt_name</i></dt> 
<dd>Gets option by selected name.</dd> 
<dt><b>setoption </b><i>opt_name opt_value</i></dt> 
<dd>Sets option by selected name.</dd> 
<dt><b>monitor </b><i>opt_style</i></dt> 
<dd>Monitors changes made to options, ports and interface information. Style can be either &quot;changed&quot; (default) or &quot;all&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-teamd/">teamd</a></b>(8), <b><a href="/docs/linux/man/8-teamdctl/">teamdctl</a></b>(8), <b><a href="/docs/linux/man/5-teamd-conf/">teamd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Jiri Pirko is the original author and current maintainer of libteam.</p>
