---
title: "nfsrahead(5)"
name: "nfsrahead"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nfsrahead/"
description: "nfsrahead – Configure the readahead for NFS mounts"
---

<p>nfsrahead – Configure the readahead for NFS mounts</p>
 <h2>SYNOPSIS</h2>
<pre><code>nfsrahead [-F] [-d] &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>nfsrahead</i> is a tool intended to be used with udev to set the <i>read_ahead_kb</i> parameter of NFS mounts, according to the configuration file (see <i>CONFIGURATION</i>). <i>device</i> is the device number for the NFS backing device as provided by the kernel.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b></dt> 
<dd>Send messages to <i>stderr</i> instead of <i>syslog</i>  </dd> 
<dt><b>-d</b></dt> 
<dd>Increase the debugging level.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p><i>nfsrahead</i> is configured in <i>/etc/nfs.conf</i>, in the section titled <i>nfsrahead</i>. It accepts the following configurations.</p>

<dl> 
<dt><b>nfs=&lt;value&gt;</b></dt> 
<dd>The readahead value applied to NFSv3 mounts.  </dd> 
<dt><b>nfs4=&lt;value&gt;</b></dt> 
<dd>The readahead value applied to NFSv4 mounts.  </dd> 
<dt><b>default=&lt;value&gt;</b></dt> 
<dd>The default configuration when none of the configurations above is set.  </dd>
</dl> <h2>EXAMPLE CONFIGURATION</h2>
<p>[nfsrahead] <br/> nfs=15000 # readahead of 15000 for NFSv3 mounts <br/> nfs4=16000 # readahead of 16000 for NFSv4 mounts <br/> default=128 # default is 128</p>
 <h2>SEE ALSO</h2>
<p><b>mount.nfs</b>(8), <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5), <b>nfs.conf</b>(5), <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7), <b>bcc-readahead</b>(8)</p>
 <h2>BUGS</h2>
<p>No known bugs.</p>
 <h2>AUTHOR</h2>
<p>Thiago Rafael Becker &lt;trbecker@gmail.com&gt;</p>
