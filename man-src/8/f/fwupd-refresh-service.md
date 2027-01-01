---
title: "fwupd-refresh.service(8)"
name: "fwupd-refresh-service"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fwupd-refresh-service/"
description: "fwupd-refresh.service – message of the day integration."
---

<p><b>fwupd-refresh.service</b> - message of the day integration.</p> <h2>DESCRIPTION</h2>
<p>Message on the day integration is used to display the availability of updates when connecting to a remote console.</p>
<p>It has two elements:</p>
<dl> 
<dt>•</dt> 
<dd>Automatic firmware metadata refresh</dd> 
<dt>•</dt> 
<dd>Message of the day display</dd>
</dl>
<p>This uses a systemd timer to run on a regular cadence. To enable this, run:</p>

<pre><b></b><b></b></pre>
<pre>  systemctl enable fwupd-refresh.timer</pre><p><b></b></p><h2>NOTES</h2>
<p>The service has a timeout of 5 minutes (300 seconds) to prevent it from hanging indefinitely if network conditions are poor or if the metadata download stalls.</p>
<p>Motd display is dependent upon the availability of the update-motd snippet consumption service such as <b>pam_motd</b>.</p>
<p>To enable a proxy, set the systemd global environment in <b>/etc/systemd/system.conf</b> so all the systemd child processes have the proxy settings applied:</p>

<pre><b></b><b></b></pre>
<pre>[Manager]</pre>
<pre>DefaultEnvironment=http_proxy=“http://internal.corp:3128/ ”https_proxy=“http://internal.corp:3128/”</pre><p><b></b></p><h2>SEE ALSO</h2>
<p>&lt;<a href="/docs/linux/man/1-fwupdmgr/">fwupdmgr</a>(1)&gt; &lt;fwupd.conf(5)&gt;</p>
