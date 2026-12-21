---
title: "devlink-health(8)"
name: "devlink-health"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-health/"
description: "devlink-health – devlink health reporting and recovery"
---

<p>devlink-health – devlink health reporting and recovery</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] health { COMMAND | help }</p><p>OPTIONS := { -V[ersion] }</p><p>devlink health show [ { DEV | DEV/PORT_INDEX } reporter REPORTER ]</p><p>devlink health recover { DEV | DEV/PORT_INDEX } reporter REPORTER</p><p>devlink health diagnose { DEV | DEV/PORT_INDEX } reporter REPORTER</p><p>devlink health dump show { DEV | DEV/PORT_INDEX } reporter REPORTER</p><p>devlink health test { DEV | DEV/PORT_INDEX } reporter REPORTER</p><p>devlink health dump clear { DEV | DEV/PORT_INDEX } reporter REPORTER</p><p>devlink health set { DEV | DEV/PORT_INDEX } reporter REPORTER [ grace_period MSEC ] [ burst_period MSEC ] [ auto_recover { true | false } ] [ auto_dump { true | false } ]</p><p>devlink health help</p><h2>DESCRIPTION</h2> <h3>devlink health show - Show status and configuration on all supported reporters.</h3>
<p>Displays info about reporters registered on devlink devices and ports.</p>

<p><i>DEV</i> - specifies the devlink device. <br/> <i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<p><i>REPORTER</i> - specifies the reporter's name registered on specified devlink device or port.</p>
 <h3>devlink health recover - Initiate a recovery operation on a reporter.</h3>
<p>This action performs a recovery and increases the recoveries counter on success.</p>

<p><i>DEV</i> - specifies the devlink device. <br/> <i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<p><i>REPORTER</i> - specifies the reporter's name registered on specified devlink device or port.</p>
 <h3>devlink health diagnose - Retrieve diagnostics data on a reporter.</h3>
<p><i>DEV</i> - specifies the devlink device. <br/> <i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<p><i>REPORTER</i> - specifies the reporter's name registered on specified devlink device or port.</p>
 <h3>devlink health test - Trigger a test event on a reporter.</h3>
<p><i>DEV</i> - specifies the devlink device.</p>

<p><i>REPORTER</i> - specifies the reporter's name registered on the devlink device.</p>
 <h3>devlink health dump show - Display the last saved dump.</h3>
<p>devlink health saves a single dump per reporter. If an dump is</p>
<p>not already stored by the Devlink, this command will generate a new</p>
<p>dump. The dump can be generated either automatically when a</p>
<p>reporter reports on an error or manually at the user's request.</p>

<p><i>DEV</i> - specifies the devlink device. <br/> <i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<p><i>REPORTER</i> - specifies the reporter's name registered on specified devlink device or port.</p>
 <h3>devlink health dump clear - Delete the saved dump.</h3>
<p>Deleting the saved dump enables a generation of a new dump on</p>
<p>the next &quot;devlink health dump show&quot; command.</p>

<p><i>DEV</i> - specifies the devlink device. <br/> <i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<p><i>REPORTER</i> - specifies the reporter's name registered on specified devlink device or port.</p>
 <h3>devlink health set - Configure health reporter.</h3>
<p>Please note that some params are not supported on a reporter which doesn't support a recovery or dump method.</p>

<p><i>DEV</i> - specifies the devlink device. <br/> <i>DEV/PORT_INDEX</i> - specifies the devlink port.</p>

<p><i>REPORTER</i> - specifies the reporter's name registered on specified devlink device or port.</p>

<dl> 
<dt><b>grace_period</b><i> MSEC </i></dt> 
<dd>Time interval between consecutive auto recoveries.  </dd> 
<dt><b>burst_period</b><i> MSEC </i></dt> 
<dd>Time window for error recoveries before starting the grace period. Configuring burst_period is invalid when the grace period is disabled.  </dd> 
<dt><b>auto_recover</b> { <b>true</b> | <b>false</b> } </dt> 
<dd>Indicates whether the devlink should execute automatic recover on error.  </dd> 
<dt><b>auto_dump</b> { <b>true</b> | <b>false</b> } </dt> 
<dd>Indicates whether the devlink should execute automatic dump on error.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>devlink health show</p>
<p>List status and configuration of available reporters on devices and ports.</p>
<p>devlink health show pci/0000:00:09.0/1 reporter tx</p>
<p>List status and configuration of tx reporter registered on port on pci/0000:00:09.0/1</p>
<p>devlink health recover pci/0000:00:09.0 reporter fw_fatal</p>
<p>Initiate recovery on fw_fatal reporter registered on device on pci/0000:00:09.0.</p>
<p>devlink health recover pci/0000:00:09.0/1 reporter tx</p>
<p>Initiate recovery on tx reporter registered on port on pci/0000:00:09.0/1.</p>
<p>devlink health diagnose pci/0000:00:09.0 reporter fw</p>
<p>List diagnostics data on the specified device and reporter.</p>
<p>devlink health dump show pci/0000:00:09.0/1 reporter tx</p>
<p>Display the last saved dump on the specified port and reporter.</p>
<p>devlink health dump clear pci/0000:00:09.0/1 reporter tx</p>
<p>Delete saved dump on the specified port and reporter.</p>
<p>devlink health set pci/0000:00:09.0 reporter fw_fatal grace_period 3500</p>
<p>Set time interval between auto recoveries to minimum of 3500 msec on the specified device and reporter.</p>
<p>devlink health set pci/0000:00:09.0/1 reporter tx grace_period 3500</p>
<p>Set time interval between auto recoveries to minimum of 3500 msec on the specified port and reporter.</p>
<p>devlink health set pci/0000:00:09.0 reporter fw_fatal auto_recover false</p>
<p>Turn off auto recovery on the specified device and reporter.</p>
<p>devlink health set pci/0000:00:09.0 reporter tx burst_period 5000</p>
<p>Set the burst period to 5000 milliseconds on the specified device and reporter, prior to initiating the grace period.</p>
<p>devlink health set pci/0000:00:09.0 reporter tx grace_period 0</p>
<p>Disable grace period on the specified device and reporter. Disabling the grace period also deactivates the burst period.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8), <b>devlink-param</b>(8), <b><a href="/docs/linux/man/8-devlink-region/">devlink-region</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Aya Levin &lt;ayal@mellanox.com&gt;</p>
