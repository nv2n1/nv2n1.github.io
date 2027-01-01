---
title: "isnssetup(8)"
name: "isnssetup"
section: "8"
letter: "i"
url: "/docs/linux/man/8-isnssetup/"
description: "isnssetup – a simple script to bootstrap an iSNS server, including security"
---

<p>isnssetup – a simple script to bootstrap an iSNS server, including security</p> <h2>SYNOPSIS</h2>
<pre><code>isnssetup</code></pre><h2>DESCRIPTION</h2>
<p><b>isnssetup</b> is a command line utility for for bootstrapping your iSNS installation. It sets up the authentication credentials, sets up the <b>ServerAddress</b> to be <i>localhost</i>, and registers the appropriate values in the <b>iSNS</b> database. The <b>isnssetup</b> script does not take any options.</p>
<p>Running this script performs the following steps:</p>
<dl> 
<dt><b>•</b></dt> 
<dd>Set <b>ServerAddress</b> to <i>localhost</i> and <b>Security</b> to <i>1</i> for <b>isnsadmin.conf</b> and <b>isnsdd.conf</b>.</dd> 
<dt><b>•</b></dt> 
<dd>Initialize security files by running <b>isnsd --init</b>, copying the public key to the server key, then restarting the <b>isnsd</b> daemon, so that it sees the new authorization files.</dd> 
<dt><b>•</b></dt> 
<dd>Registering the control node policy, the control node itself, and lastly registering the server policy.</dd>
</dl>
<p>Note that this script is supplied as an example, although you should be able to use it directly if you wish. You have to be <b>root</b> to run this script successfully.</p> <h2>BUGS</h2>
<p>This script does not take <b>systemd</b> into account, so you may have to modify it to get it to work on a modern system.</p> <h2>SEE ALSO</h2>
<p>RFC 4171, <b><a href="/docs/linux/man/8-isnsadm/">isnsadm</a></b>(8), <b><a href="/docs/linux/man/8-isnsd/">isnsd</a></b>(8), <b><a href="/docs/linux/man/5-isns_config/">isns_config</a></b>(5).</p> <h2>AUTHORS</h2>
<p>Olaf Kirch &lt;olaf.kirch@oracle.com&gt;</p>
