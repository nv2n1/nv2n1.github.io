---
title: "lctl-network(8)"
name: "lctl-network"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-network/"
description: "lctl-network – start or stop an LNet network or set network type"
---

<p>lctl-network – start or stop an LNet network or set network type</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl network</code></td> <td>{<b>up</b>|<b>down</b>} | {<b>configure</b>|<b>unconfigure</b>} | {<b>tcp</b>|<b>o2ib</b>}</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl network</b> is used to start or stop LNet and LNet configuration on a client, server, or router. <b>lctl net</b> is an alias for <b>lctl network</b>. However, <b>netctl lnet</b> is the preferred command for configuring and unconfiguring network interfaces.</p>
<p>The Lustre software automatically starts and stops LNet, but it can also be manually stopped or started in a standalone manner. This is particularly useful to verify that your networking setup is working correctly before you attempt to start the Lustre file system, or necessary for Lustre routers which only need the LND and LNet modules.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>up</b></dt> 
<dd>Starts LNet. The LNet modules must be loaded first.</dd> 
<dt><b>down</b></dt> 
<dd>Stops LNet</dd> 
<dt><b>configure</b></dt> 
<dd>Loads LNet configuration</dd> 
<dt><b>unconfigure</b></dt> 
<dd>Clears LNet configuration. This step is necessary for standalone routers to remove LNet references before the LNet modules can be removed.</dd>
</dl> <h2>NOTES</h2>
<p>Since Lustre 2.15.0 the lustre_rmmod script calls <b>lnetctl lnet unconfigure</b> or <b>lctl network down</b> command internally to stop the LNet network interfaces. Otherwise the lustre_rmmod utility does not work if you have manually run the <b>lctl network</b> <i>up</i> command.</p>
<p>Attempting to remove <b>lustre</b>(7) modules prior to stopping the network may result in a crash or an LNet hang. If this occurs, the node must be rebooted (in most cases). Make sure that the Lustre network and file system are stopped prior to unloading the modules.</p> <h2>EXAMPLES</h2>
<p>To load the module and start LNet:</p> <pre><b># modprobe lnet</b>
<b># lctl network up</b>
LNet configured
</pre> <p>To stop LNet and remove the module:</p> <pre><b># lctl network down</b>
LNet ready to unload
<b># rmmod lnet</b>
</pre> <p>To load LNet configuration in standalone mode:</p> <pre><b># lctl network configure</b>
LNet configured
</pre> <p>To clear the LNet configuration:</p> <pre><b># lctl network unconfigure</b>
LNet ready to unload
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl network</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 0.6.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lnetctl</b>(8)</p>
