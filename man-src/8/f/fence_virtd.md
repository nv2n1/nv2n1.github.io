---
title: "fence_virtd(8)"
name: "fence_virtd"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_virtd/"
description: "fence_virtd – Fencing host for virtual machines"
---

<p>fence_virtd – Fencing host for virtual machines</p>
 <h2>DESCRIPTION</h2>
<p>fence_virtd is a host daemon designed to route fencing requests for virtual machines.</p>
<p>Fence_virt and fence_xvm talk to fence_virtd, which supports multiple backend plugins, including: <br/> - libvirt for single-node operation <br/> - Corosync CPG and libvirt when using Linux-cluster release 3.0.0 or later <br/> - libvirt-qpid for multi-node, non-cluster operation</p>
<p>For compatibility, fence_xvm from linux-cluster release 2 may talk to fence_virtd.</p>

<p>fence_virtd accepts a few options on the command line, but most options are read from fence_virt.conf.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Specify debug level, e.g. &quot;-d99&quot;  </dd> 
<dt><b>-c</b></dt> 
<dd>Interactively prompt user for configuration information  </dd> 
<dt><b>-f</b></dt> 
<dd>Specify an alternate configuration file instead of /etc/fence_virt.conf  </dd> 
<dt><b>-F</b></dt> 
<dd>Do not fork into background after starting (overrides any setting in fence_virt.conf)  </dd> 
<dt><b>-w</b></dt> 
<dd>Wait for backend to be available (overrides any setting in fence_virt.conf)  </dd> 
<dt><b>-p</b></dt> 
<dd>Specify the full path to the pid file used to record the active process pid.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-fence_virt/">fence_virt</a>(8), <a href="/docs/linux/man/8-fence_xvm/">fence_xvm</a>(8), fence(8), <a href="/docs/linux/man/5-fence_virt-conf/">fence_virt.conf</a>(5)</p>
