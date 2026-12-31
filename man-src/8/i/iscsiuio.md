---
title: "iscsiuio(8)"
name: "iscsiuio"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iscsiuio/"
description: "iscsiuio – iSCSI UserSpace I/O driver"
---

<p>iscsiuio – iSCSI UserSpace I/O driver</p> <h2>SYNOPSIS</h2>
<pre><code>iscsiuio [-d-f-v]</code></pre><h2>DESCRIPTION</h2>
<p>iscsiuio is the UserSpace I/O driver for the QLogic NetXtreme II BCM5706/5708/5709 series PCI/PCI-X Gigabit Ethernet Network Interface Card (NIC) and for the QLogic NetXtreme II BCM57710/57711/57712/57800/57810/57840 series PCI-E 10 Gigabit Ethernet Network Interface Card. The driver has been tested on 2.6.28 kernels and above.</p>
<p>Refer to the README.TXT from the driver package on how to compile and install the driver.</p>
<p>Refer to various Linux documentations on how to configure network protocol and address.</p>  <h2>PARAMETERS</h2>
<p>There are very few parameters when running this application.</p>
<dl> 
<dt><b>-d|--debug</b><i>&lt;debug</i><b>level&gt;</b></dt> 
<dd>This is to enable debug mode where debug messages will be sent to stdout The following debug modes are supported</dd>
</dl>

<p>DEBUG 4 - Print all messages</p><p>INFO 3 - Print messages needed to follow the uIP code (default)</p>
<p>WARN 2 - Print warning messages</p>
<p>ERROR 1 - Only print critical errors</p> <dl> 
<dt><b>-f|--foreground</b></dt> 
<dd>This is to enable foreground mode so that this application doesn't get sent into the background.</dd> 
<dt><b>-v|--version</b></dt> 
<dd>This is to print the version.</dd> 
<dt><b>-p|--pid</b><i>&lt;pidfile&gt;</i></dt> 
<dd>Use pidfile (default /run/iscsiuio.pid )</dd> 
<dt><b>-h|--help</b></dt> 
<dd>Display this help and exit.   </dd>
</dl> <h2>AUTHOR</h2>
<p>Benjamin Li - benli@broadcom.com</p>
<p>Eddie Wai - eddie.wai@broadcom.com</p> <h2>Maintained by</h2>
<p>QLogic-Storage-Upstream@qlogic.com</p>
