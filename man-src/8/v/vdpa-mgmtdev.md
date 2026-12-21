---
title: "vdpa-mgmtdev(8)"
name: "vdpa-mgmtdev"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdpa-mgmtdev/"
description: "vdpa-mgmtdev – vdpa management device view"
---

<p>vdpa-mgmtdev – vdpa management device view</p> <h2>SYNOPSIS</h2>
<p>vdpa mgmtdev { COMMAND| help }</p><p>OPTIONS := { -V[ersion] }</p><p>vdpa mgmtdev show [ MGMTDEV ]</p><p>vdpa mgmtdev help</p><h2>DESCRIPTION</h2> <h3>vdpa mgmtdev show - display vdpa management device attributes</h3>
<p><i>MGMTDEV</i> - specifies the vdpa management device to show. If this argument is omitted all management devices are listed.</p>
 <h2>EXAMPLES</h2>
<p>vdpa mgmtdev show</p>
<p>Shows all the vdpa management devices on the system.</p>
<p>vdpa mgmtdev show bar</p>
<p>Shows the specified vdpa management device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-vdpa/">vdpa</a></b>(8), <b><a href="/docs/linux/man/8-vdpa-dev/">vdpa-dev</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Parav Pandit &lt;parav@nvidia.com&gt;</p>
