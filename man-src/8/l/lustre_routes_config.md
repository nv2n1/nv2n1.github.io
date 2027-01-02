---
title: "lustre_routes_config(8)"
name: "lustre_routes_config"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lustre_routes_config/"
description: "lustre_routes_config – Configure routes dynamically"
---

<p>lustre_routes_config – Configure routes dynamically</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lustre_routes_config</code></td> <td>[<b>--setup</b>|<b>--cleanup</b>|<b>--dry-run</b>|<b>--verbose</b>] <i>CONFIG_FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>lustre_routes_config sets or cleans up LNET routes from the specified config file. /etc/lnet_routes.conf file can be used to automatically configure routes on LNET startup.</p>
<p>The format of the config file is:</p>
<table> <tr> <td><code>NETWORK: {</code></td> <td><b>gateway</b>: <i>GATEWAY</i>@<i>EXIT_NETWORK</i> [<b>hop</b>: <i>HOP</i>] [<b>priority</b>: <i>PRIOIRTY</i>] }</td> </tr>
</table> <h2>OPTIONS</h2>
<dl> 
<dt><b>--setup</b></dt> 
<dd>Configure routes listed in config_file</dd> 
<dt><b>--cleanup</b></dt> 
<dd>Unconfigure routes listed in config_file</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Echo commands to be run, but do not execute them</dd> 
<dt><b>--verbose</b></dt> 
<dd>Echo commands before they are executed</dd>
</dl> <h2>FILES</h2>
<p>/etc/lnet_routes.conf</p> <h2>NOTES</h2>
<p>An LNET router is identified when its local NID appears within the list of routes. However, this can not be achieved by the use of this script, since the script only adds extra routes after the role of the router is determined. To ensure that a router is identified correctly, make sure to add its local NID in the routes parameter in the modprobe lustre configuration file.</p> <h2>EXAMPLES</h2>
<p>An example of a config file that the script expects:</p> <pre>tcp1: { gateway: 10.1.1.2@tcp0, priority: 3 }
tcp4: { gateway: 10.3.3.4@tcp }
tcp6: { gateway: 10.3.3.6@tcp, hop: 2, priority: 5 }
tcp7: { gateway: 10.3.3.[6-12]@tcp, priority: 20, hop: 8 }
</pre> <p>An example of script execution:</p> <pre>lustre_routes_config --setup &lt;path/to/routes_config_file&gt;
lustre_routes_config --cleanup &lt;path/to/routes_config_file&gt;
</pre> <h2>AUTHORS</h2>
<p>Amir Shehata</p> <h2>AVAILABILITY</h2>
<p><b>lustre_routes_config</b> is part of the <b>lustre</b>(7) filesystem package since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>nids</b>(5), <b>lustre</b>(7), <b>lctl</b>(8), <b>lustre_routes_conversion</b>(8)</p>
