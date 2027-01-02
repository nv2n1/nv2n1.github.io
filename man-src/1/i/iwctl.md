---
title: "iwctl(1)"
name: "iwctl"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iwctl/"
description: "iwctl – Internet wireless control utility"
---

<p>iwctl - Internet wireless control utility</p> <h2>SYNOPSIS</h2>
<pre><code>iwctl [options ...] [commands ...]</code></pre><h2>DESCRIPTION</h2>
<p>Tool for configuring <b>iwd</b> daemon via D-Bus interface. It supports both an interactive mode and command line mode.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--username<b>,</b><b> -u</b></b></dt> 
<dd>Provide username.</dd> 
<dt><b>--password<b>,</b><b> -p</b></b></dt> 
<dd>Provide password.</dd> 
<dt><b>--passphrase<b>,</b><b> -P</b></b></dt> 
<dd>Provide passphrase.</dd> 
<dt><b>--dont-ask<b>,</b><b> -v</b></b></dt> 
<dd>Don't ask for missing credentials.</dd> 
<dt><b>--help<b>,</b><b> -h</b></b></dt> 
<dd>Show help message and exit.</dd>
</dl><h2>EXAMPLES</h2> <h3>Interactive mode</h3>
<p>To start an interactive mode and list all available commands do: .. code-block:</p> 
<pre>$ iwctl
[iwd]# help
</pre>
<p>To connect to a network: .. code-block:</p> 
<pre>[iwd]# device list
[iwd]# station DEVICE scan
[iwd]# station DEVICE get-networks
[iwd]# station DEVICE connect SSID
</pre>
<h3>Command line mode</h3>
<p>To list all available commands in command line mode and exit do: .. code-block:</p> 
<pre>$ iwctl --help
</pre>
<p>To connect to a network: .. code-block:</p> 
<pre>$ iwctl device list
$ iwctl station DEVICE scan
$ iwctl station DEVICE get-networks
$ iwctl --passphrase=PASSPHRASE station DEVICE connect SSID
</pre>
<h2>SEE ALSO</h2>
<p>iwd(8)</p> <h2>Author</h2>
<p>Marcel Holtmann &lt;marcel@holtmann.org&gt;</p> <h2>Copyright</h2>
<p>2013-2019 Intel Corporation</p>
