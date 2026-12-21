---
title: "devlink-sb(8)"
name: "devlink-sb"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-sb/"
description: "devlink-sb – devlink shared buffer configuration"
---

<p>devlink-sb – devlink shared buffer configuration</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] sb { COMMAND | help }</p><p>OPTIONS := { -V[ersion] | -n[no-nice-names] }</p><p>devlink sb show [ DEV [ sb SB_INDEX ] ]</p><p>devlink sb pool show [ DEV [ sb SB_INDEX ] pool POOL_INDEX ]</p><p>devlink sb pool set DEV [ sb SB_INDEX ] pool POOL_INDEX size POOL_SIZE thtype { static | dynamic }</p><p>devlink sb port pool show [ DEV/PORT_INDEX [ sb SB_INDEX ] pool POOL_INDEX ]</p><p>devlink sb port pool set DEV/PORT_INDEX [ sb SB_INDEX ] pool POOL_INDEX th THRESHOLD</p><p>devlink sb tc bind show [ DEV/PORT_INDEX [ sb SB_INDEX ] tc TC_INDEX type { ingress | egress } ]</p><p>devlink sb tc bind set DEV/PORT_INDEX [ sb SB_INDEX ] tc TC_INDEX type { ingress | egress } pool POOL_INDEX th THRESHOLD</p><p>devlink sb occupancy show { DEV | DEV/PORT_INDEX } [ sb SB_INDEX ]</p><p>devlink sb occupancy snapshot DEV [ sb SB_INDEX ]</p><p>devlink sb occupancy clearmax DEV [ sb SB_INDEX ]</p><p>devlink sb help</p><h2>DESCRIPTION</h2> <h3>devlink sb show - display available shared buffers and their attributes</h3>
<p><i>DEV</i> - specifies the devlink device to show shared buffers. If this argument is omitted all shared buffers of all devices are listed.</p>

<p><i>SB_INDEX</i> - specifies the shared buffer. If this argument is omitted shared buffer with index 0 is selected. Behaviour of this argument it the same for every command.</p>
 <h3>devlink sb pool show - display available pools and their attributes</h3>
<p><i>DEV</i> - specifies the devlink device to show pools. If this argument is omitted all pools of all devices are listed.</p>
<p>Display available pools listing their <b>type, size, thtype</b> and <b>cell_size. cell_size</b> is the allocation granularity of memory within the shared buffer. Drivers may round up, round down or reject <b>size</b> passed to the set command if it is not multiple of <b>cell_size.</b></p>
 <h3>devlink sb pool set - set attributes of pool</h3>
<p><i>DEV</i> - specifies the devlink device to set pool.</p>

<dl> 
<dt><b>size</b><i> POOL_SIZE</i></dt> 
<dd>size of the pool in Bytes.  </dd> 
<dt><b>thtype</b> { <b>static</b> | <b>dynamic</b> } </dt> 
<dd>pool threshold type. <p><i>static</i> - Threshold values for the pool will be passed in Bytes.</p> <p><i>dynamic</i> - Threshold values (&quot;to_alpha&quot;) for the pool will be used to compute alpha parameter according to formula: <br/> <br/> alpha = 2 ^ (to_alpha - 10)</p> <p> <br/> The range of the passed value is between 0 to 20. The computed alpha is used to determine the maximum usage of the flow: <br/> <br/> <br/> max_usage = alpha / (1 + alpha) * Free_Buffer</p>  </dd>
</dl> <h3>devlink sb port pool show - display port-pool combinations and threshold for each</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<dl> 
<dt><b>pool</b><i> POOL_INDEX</i></dt> 
<dd>pool index.  </dd>
</dl> <h3>devlink sb port pool set - set port-pool threshold</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<dl> 
<dt><b>pool</b><i> POOL_INDEX</i></dt> 
<dd>pool index.  </dd> 
<dt><b>th</b><i> THRESHOLD</i></dt> 
<dd>threshold value. Type of the value is either Bytes or &quot;to_alpha&quot;, depends on <b>thtype</b> set for the pool.  </dd>
</dl> <h3>devlink sb tc bind show - display port-TC to pool bindings and threshold for each</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<dl> 
<dt><b>tc</b><i> TC_INDEX</i></dt> 
<dd>index of either ingress or egress TC, usually in range 0 to 8 (depends on device).  </dd> 
<dt><b>type</b> { <b>ingress</b> | <b>egress</b> } </dt> 
<dd>TC type.  </dd>
</dl> <h3>devlink sb tc bind set - set port-TC to pool binding with specified threshold</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<dl> 
<dt><b>tc</b><i> TC_INDEX</i></dt> 
<dd>index of either ingress or egress TC, usually in range 0 to 8 (depends on device).  </dd> 
<dt><b>type</b> { <b>ingress</b> | <b>egress</b> } </dt> 
<dd>TC type.  </dd> 
<dt><b>pool</b><i> POOL_INDEX</i></dt> 
<dd>index of pool to bind this to.  </dd> 
<dt><b>th</b><i> THRESHOLD</i></dt> 
<dd>threshold value. Type of the value is either Bytes or &quot;to_alpha&quot;, depends on <b>thtype</b> set for the pool.  </dd>
</dl> <h3>devlink sb occupancy show - display shared buffer occupancy values for device or port</h3>
<p>This command is used to browse shared buffer occupancy values. Values are showed for every port-pool combination as well as for all port-TC combinations (with pool this port-TC is bound to). Format of value is: <br/> <br/> current_value/max_value <br/> Note that before showing values, one has to issue <b>occupancy snapshot</b> command first.</p>

<p><i>DEV</i> - specifies the devlink device to show occupancy values for.</p>
<p><i>DEV/PORT_INDEX</i> - specifies the devlink port to show occupancy values for.</p>
 <h3>devlink sb occupancy snapshot - take occupancy snapshot of shared buffer for device</h3>
<p>This command is used to take a snapshot of shared buffer occupancy values. After that, the values can be showed using <b>occupancy show</b> command.</p>

<p><i>DEV</i> - specifies the devlink device to take occupancy snapshot on.</p>
 <h3>devlink sb occupancy clearmax - clear occupancy watermarks of shared buffer for device</h3>
<p>This command is used to reset maximal occupancy values reached for whole device. Note that before browsing reset values, one has to issue <b>occupancy snapshot</b> command.</p>

<p><i>DEV</i> - specifies the devlink device to clear occupancy watermarks on.</p>
 <h2>EXAMPLES</h2>
<p>devlink sb show</p>
<p>List available share buffers.</p>
<p>devlink sb pool show</p>
<p>List available pools and their config.</p>
<p>devlink sb port pool show pci/0000:03:00.0/1 pool 0</p>
<p>Show port-pool setup for specified port and pool.</p>
<p>sudo devlink sb port pool set pci/0000:03:00.0/1 pool 0 th 15</p>
<p>Change threshold for port specified port and pool.</p>
<p>devlink sb tc bind show pci/0000:03:00.0/1 tc 0 type ingress</p>
<p>Show pool binding and threshold for specified port and TC.</p>
<p>sudo devlink sb tc bind set pci/0000:03:00.0/1 tc 0 type ingress pool 0 th 9</p>
<p>Set pool binding and threshold for specified port and TC.</p>
<p>sudo devlink sb occupancy snapshot pci/0000:03:00.0</p>
<p>Make a snapshot of occupancy of shared buffer for specified devlink device.</p>
<p>devlink sb occupancy show pci/0000:03:00.0/1</p>
<p>Show occupancy for specified port from the snapshot.</p>
<p>sudo devlink sb occupancy clearmax pci/0000:03:00.0</p>
<p>Clear watermarks for shared buffer of specified devlink device.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Jiri Pirko &lt;jiri@mellanox.com&gt;</p>
