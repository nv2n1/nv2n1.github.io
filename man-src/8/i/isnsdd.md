---
title: "isnsdd(8)"
name: "isnsdd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-isnsdd/"
description: "isnsdd – iSNS discovery daemon"
---

<p>isnsdd – iSNS discovery daemon</p> <h2>SYNOPSIS</h2>
<pre><code>isnsdd [-f] [-c filename] [-d debug-facility]</code></pre><h2>DESCRIPTION</h2>
<p><b>Isnsdd</b> is a client side daemon for iSNS. It registers storage nodes and portals with the iSNS service, and refreshes these registrations in a timely manner.</p>
<p>The daemon also registers itself to receive SCN notifications, and processes these. It can be configured to invoke an external helper application for each status notification received. The path name of the helper application can be specified via the <b>SCNCallout</b> option in the configuration file.</p> <h2>OPTIONS</h2>
<p>By default, <b>isnsd</b> will take most of its settings from the configuration file <b>/etc/isns/isnsdd.conf</b>, with the addition of the following command line options:</p>
<dl> 
<dt><b>--config</b><i> filename, </i><b>-c</b><i> filename</i></dt> 
<dd>This option overrides the default configuration file.</dd> 
<dt><b>--foreground</b>,<b>-f</b></dt> 
<dd>By default, <b>isnsd</b> will put itself into the background. By specifying this option, you can tell it to run in the foreground. Any error messages or debug output will be printed to the console rather than being sent to syslog.</dd> 
<dt><b>--role</b><i> role</i></dt> 
<dd>This tells the discovery daemon in which capacity is should register itself with the iSNS server. <i>Role</i> can be either <b>initiator</b>, or <b>control</b>. The default is to register as an initiator.</dd>
<dd>Registering target nodes needs to use a different mechanism, as the iSCSI target server needs to inform the discovery daemon about each exported target separately. This is not implemented yet.</dd></dl>
<dl> 
<dt><b>--debug</b><i> facility, </i><b>-d</b><i> facility</i></dt> 
<dd>enables debugging. Valid facilities are</dd>
</dl>

<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>socket</b></td> <td>network send/receive</td> </tr> <tr> <td style="border-right-style: solid;"><b>auth</b></td> <td>authentication and security related information</td> </tr> <tr> <td style="border-right-style: solid;"><b>message</b></td> <td>iSNS protocol layer</td> </tr> <tr> <td style="border-right-style: solid;"><b>state</b></td> <td>database state</td> </tr> <tr> <td style="border-right-style: solid;"><b>scn</b></td> <td>SCN (state change notification) messages</td> </tr> <tr> <td style="border-right-style: solid;"><b>esi</b></td> <td>ESI (entity status inquiry) messages</td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>all of the above</td> </tr>
</table> <h2>SEE ALSO</h2>
<p>RFC 4171, <b><a href="/docs/linux/man/8-isnsd/">isnsd</a></b>(8), <b><a href="/docs/linux/man/8-isnsadm/">isnsadm</a></b>(8), <b><a href="/docs/linux/man/5-isns_config/">isns_config</a></b>(5).</p> <h2>AUTHORS</h2>
<p>Olaf Kirch &lt;olaf.kirch@oracle.com&gt;</p>
