---
title: "netconf-subsystem(1)"
name: "netconf-subsystem"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netconf-subsystem/"
description: "netconf-subsystem – thin client to access netconfd server"
---

<p>netconf-subsystem – thin client to access netconfd server</p>
 <h2>SYNOPSIS</h2>
<pre><code>   netconf-subsystem</code></pre><h2>DESCRIPTION</h2>
<p><b>netconf-subsystem</b> is a thin-client application that is called by the OpenSSH server to access the netconfd server, when the 'netconf' subsystem is requested.</p> <h2>USAGE</h2>
<p>The location of this program needs to be configured in the /etc/ssh/sshd_config file. The following configuration needs to be present:</p>
<pre>  Port 22
  Port 830
  Subsystem netconf /usr/sbin/netconf-subsystem
</pre>
<p>The actual filespec in the last line will depend on the location that this program is installed. The default value is shown in the example above.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--<b>ncxserver-sockname</b>=port@filespec</dt> 
<dd>Specifies the corresponding pairs of SSH ports and UNIX socket names. This option allows multiple netconfd instances to run on the same host. <p>/etc/ssh/sshd_config:</p> <pre>...
Port 830
Port 1830
Port 2830
Subsystem netconf &quot;/usr/sbin/netconf-subsystem --ncxserver-sockname=830@/tmp/ncxserver.sock --ncxserver-sockname=1830@/tmp/ncxserver-right.sock --ncxserver-sockname=2830@/tmp/ncxserver-middle.sock&quot;
...</pre>  </dd>
</dl> <h2>AUTHORS</h2>
<p>Andy Bierman, &lt;andy at netconfcentral dot org&gt;</p>
<p>Vladimir Vassilev, &lt;vladimir at lightside-instruments dot com&gt;</p> <h2>SEE ALSO</h2>
<p><b>netconfd</b>(1)</p>
