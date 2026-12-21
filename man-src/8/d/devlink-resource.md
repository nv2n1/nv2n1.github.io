---
title: "devlink-resource(8)"
name: "devlink-resource"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-resource/"
description: "devlink-resource – devlink device resource configuration"
---

<p>devlink-resource – devlink device resource configuration</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] resource { COMMAND | help }</p><p>OPTIONS := { -v[erbose] }</p><p>devlink resource show [ DEV[/PORT_INDEX] | scope { dev | port } ]</p><p>devlink resource help</p><p>devlink resource set DEV path RESOURCE_PATH size RESOURCE_SIZE</p><h2>DESCRIPTION</h2> <h3>devlink resource show - display devlink device resources</h3>
<p><i>DEV</i> - specifies the devlink device to show. If omitted, all devices are listed.</p>
<p> <br/> Format is: <br/> BUS_NAME/BUS_ADDRESS</p>

<p><i>PORT_INDEX</i> - specifies the port to show resources for. When given, only port-level resources for that port are shown.</p>
<p> <br/> Format is: <br/> BUS_NAME/BUS_ADDRESS/PORT_INDEX</p>

<dl> 
<dt><b>scope</b><i> { dev | port }</i></dt> 
<dd>Filter resources by scope. <b>dev</b> shows only device-level resources. <b>port</b> shows only port-level resources. When omitted, resources of both scopes are shown.  </dd>
</dl> <h3>devlink resource set - sets resource size of specific resource</h3>
<p><i>DEV</i> - specifies the devlink device.</p>

<dl> 
<dt><b>path</b><i> RESOURCE_PATH</i></dt> 
<dd>Resource's path.  </dd> 
<dt><b>size</b><i> RESOURCE_SIZE</i></dt> 
<dd>The new resource's size.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>devlink resource show</p>
<p>Shows resources for all devlink devices.</p>
<p>devlink resource show pci/0000:01:00.0</p>
<p>Shows the resources of the specified devlink device.</p>
<p>devlink resource show pci/0000:01:00.0/1</p>
<p>Shows port-level resources for port 1 of the specified devlink device.</p>
<p>devlink resource set pci/0000:01:00.0 path /kvd/linear size 98304</p>
<p>Sets the size of the specified resource for the specified devlink device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8), <b><a href="/docs/linux/man/8-devlink-sb/">devlink-sb</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Arkadi Sharshevsky &lt;arkadis@mellanox.com&gt;</p>
