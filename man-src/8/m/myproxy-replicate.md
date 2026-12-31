---
title: "myproxy-replicate(8)"
name: "myproxy-replicate"
section: "8"
letter: "m"
url: "/docs/linux/man/8-myproxy-replicate/"
description: "myproxy-replicate – Stores data from the MyProxy master repository to all the slave servers."
---

<p><b>myproxy-replicate</b> - Stores data from the MyProxy master repository to all the slave servers.</p> <h2>SYNOPSIS</h2>
<p>myproxy-replicate [options] ...</p><pre><code>  Options:
     [-verbose⎪-v]                      Print copious output
     [-help⎪-h]                         Print usage
     [-storage⎪-r]=&lt;path to repository&gt; Directory of the MyProxy repository.
     [-config⎪-c]=&lt;path to config file&gt; Directory of the MyProxy Server
                                        configuration file.
     [-debug⎪-d]                        Run in debug mode</code></pre><h2>DESCRIPTION</h2>
<p><b>myproxy-replicate</b> Replicates data.</p>
<p>This utility will read a specified MyProxy repository and send any new or changed data to a slave MyProxy server. The slave servers are specified in the <b></b><b><i>myproxy-server.config</i></b><b>(5)</b> file.</p>
<p>This utility will need to run at some specified interval in order to keep the slave repositories semi current with the Master repository. This can best be accomplished using cron, or some similar mechanism.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>-verbose</b></dt> 
<dd>Enables verbose debugging output to the terminal.</dd> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-u</b>, <b>-usage</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-r</b> <i>dir</i>, <b>-storage</b> <i>dir</i></dt> 
<dd>Specifies the location of the credential storage directory. The directory must be accessible only by the user running the <b>myproxy-server</b> process for security reasons. Default: /var/lib/myproxy or /var/myproxy or $GLOBUS_LOCATION/var/myproxyA</dd> 
<dt><b>-c</b> <i>file</i>, <b>-config</b> <i>file</i></dt> 
<dd>Specifies the location of the myproxy-server configuration file. Default: /etc/myproxy-server.config or <br/> $GLOBUS_LOCA-TION/etc/myproxy-server.config</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></i>(1) <i><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></i>(1) <i><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></i>(1) <i>myproxy-delegate</i>(1) <i><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></i>(8) <i><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></i>(5)</p>
