---
title: "devlink(8)"
name: "devlink"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink/"
description: "devlink – Devlink tool"
---

<p>devlink – Devlink tool</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] { dev|port|monitor|sb|resource|region|health|trap|rate|lc|dpipe } { COMMAND | help }</p><p>devlink [ -force ] -batch filename</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>,<b> --Version</b></dt> 
<dd>Print the version of the <b>devlink</b> utility and exit.  </dd> 
<dt><b>-b</b>,<b> -batch </b>&lt;FILENAME&gt;</dt> 
<dd>Read commands from provided file or standard input and invoke them. The first failure will cause termination of devlink.  </dd> 
<dt><b>-force</b></dt> 
<dd>Don't terminate devlink on errors in batch mode. If there were any errors during execution of the commands, the application return code will be non zero.  </dd> 
<dt><b>-n</b>,<b> --no-nice-names</b></dt> 
<dd>Turn off printing out nice names, for example netdevice ifnames instead of devlink port identification.  </dd> 
<dt><b>-j</b>,<b> --json</b></dt> 
<dd>Generate JSON output.  </dd> 
<dt><b>-p</b>,<b> --pretty</b></dt> 
<dd>When combined with -j generate a pretty JSON output.  </dd> 
<dt><b>-v</b>,<b> --verbose</b></dt> 
<dd>Turn on verbose output.  </dd> 
<dt><b>-s</b>,<b> --statistics</b></dt> 
<dd>Output statistics.  </dd> 
<dt><b>-N</b>,<b> -Netns </b>&lt;NETNSNAME&gt;</dt> 
<dd>Switches to the specified network namespace.  </dd> 
<dt><b>-i</b>,<b> --iec</b></dt> 
<dd>Print human readable rates in IEC units (e.g. 1Ki = 1024).  </dd> 
<dt><b>-x</b>,<b> --hex</b></dt> 
<dd>Print dump numbers in hexadecimal format.  </dd>
</dl> <h3><i>OBJECT</i></h3>
<dl> 
<dt><b>dev</b></dt> 
<dd>- devlink device.  </dd> 
<dt><b>port</b></dt> 
<dd>- devlink port.  </dd> 
<dt><b>monitor</b></dt> 
<dd>- watch for netlink messages.  </dd> 
<dt><b>sb</b></dt> 
<dd>- devlink shared buffer configuration.  </dd> 
<dt><b>resource</b></dt> 
<dd>- devlink device resource configuration.  </dd> 
<dt><b>region</b></dt> 
<dd>- devlink address region access.  </dd> 
<dt><b>health</b></dt> 
<dd>- devlink reporting and recovery.  </dd> 
<dt><b>trap</b></dt> 
<dd>- devlink trap configuration.  </dd> 
<dt><b>rate</b></dt> 
<dd>- devlink rate object configuration.  </dd> 
<dt><b>lc</b></dt> 
<dd>- devlink line card configuration.  </dd> 
<dt><b>dpipe</b></dt> 
<dd>- devlink datapath pipeline visualization.  </dd>
</dl> <h3><i>COMMAND</i></h3>
<p>Specifies the action to perform on the object. The set of possible actions depends on the object type. As a rule, it is possible to <b>show</b> (or <b>list</b> ) objects, but some objects do not allow all of these operations or have some additional commands. The <b>help</b> command is available for all objects. It prints out a list of available commands and argument syntax conventions.</p>
<p>If no command is given, some default command is assumed. Usually it is <b>list</b> or, if the objects of this class cannot be listed, <b>help</b>.</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8), <b><a href="/docs/linux/man/8-devlink-sb/">devlink-sb</a></b>(8), <b><a href="/docs/linux/man/8-devlink-resource/">devlink-resource</a></b>(8), <b><a href="/docs/linux/man/8-devlink-region/">devlink-region</a></b>(8), <b><a href="/docs/linux/man/8-devlink-health/">devlink-health</a></b>(8), <b><a href="/docs/linux/man/8-devlink-trap/">devlink-trap</a></b>(8), <b><a href="/docs/linux/man/8-devlink-rate/">devlink-rate</a></b>(8), <b>devlink-lc</b>(8), <b><a href="/docs/linux/man/8-devlink-dpipe/">devlink-dpipe</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Jiri Pirko &lt;jiri@mellanox.com&gt;</p>
