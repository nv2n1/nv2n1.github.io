---
title: "lnet(7)"
name: "lnet"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lnet/"
description: "LNet"
---

<p>LNet</p> <h2>SYNOPSIS</h2>
<p>A lightweight and efficient network communication protocol that supports message passing for RPC request processing and RDMA for bulk data movement.</p><h2>DESCRIPTION</h2>
<p><b>LNet</b> is a high performance networking protocol. It is most commonly used by the Lustre filesystem.</p>
<p>LNet supports many commonly-used network types, such as InfiniBand and IP networks, and allows simultaneous availability across multiple network types with routing between them. Remote direct memory access (RDMA) is permitted when supported by underlying networks using the appropriate Lustre network driver (LND). High availability and recovery features enable transparent recovery in conjunction with failover servers.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>lnetctl</b>(8)</dt> 
<dd>A low-level tool for administrators to control LNet configuration.</dd> 
<dt><b>lst</b>(8)</dt> 
<dd>A low-level tool for administrators to confirm that LNet has been properly installed and configured. The self-test also confirms that LNet and the network software and hardware underlying it are performing according to expectations.</dd>
</dl> <h2>BUGS</h2>
<p>Please report all bugs to https://jira.whamcloud.com/</p> <h2>AVAILABILITY</h2>
<p><b>The</b> <b>LNet</b>(7) packages are available for download, alongside Lustre, at: <br/> https://downloads.whamcloud.com/ and GPL source code is available at: <br/>
</p>
<ul> <li>https://git.whamcloud.com/fs/lustre-release.git</li> <li>https://github.com/lustre/lustre-release</li>
</ul> <h2>SEE ALSO</h2>
<p><b>lnetctl</b>(8), <b>lst</b>(8), <b>lctl</b>(8), <b>lustre</b>(7)</p>
