---
title: "devlink-region(8)"
name: "devlink-region"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-region/"
description: "devlink-region – devlink address region access"
---

<p>devlink-region – devlink address region access</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] region { COMMAND | help }</p><p>OPTIONS := { -V[ersion] | -n[no-nice-names] }</p><p>devlink region show [ DEV/REGION ]</p><p>devlink region new DEV/REGION [ snapshot SNAPSHOT_ID ]</p><p>devlink region del DEV/REGION snapshot SNAPSHOT_ID</p><p>devlink region dump DEV/REGION snapshot SNAPSHOT_ID</p><p>devlink region read DEV/REGION [ snapshot SNAPSHOT_ID ] address ADDRESS length LENGTH</p><p>devlink region help</p><h2>DESCRIPTION</h2> <h3>devlink region show - Show all supported address regions names, snapshots and sizes</h3>
<p><i>DEV/REGION</i> - specifies the devlink device and address-region to query.</p>
 <h3>devlink region new - Create a snapshot specified by address-region name and snapshot ID</h3>
<p><i>DEV/REGION</i> - specifies the devlink device and address-region to snapshot</p>

<p>snapshot <i>SNAPSHOT_ID</i> - optionally specifies the snapshot ID to assign. If not specified, devlink will assign a unique ID to the snapshot.</p>
 <h3>devlink region del - Delete a snapshot specified by address-region name and snapshot ID</h3>
<p><i>DEV/REGION</i> - specifies the devlink device and address-region to delete the snapshot from</p>

<p>snapshot <i>SNAPSHOT_ID</i> - specifies the snapshot ID to delete</p>
 <h3>devlink region dump - Dump all the available data from a region or from snapshot of a region</h3>
<p><i>DEV/REGION</i> - specifies the device and address-region to dump from.</p>

<p>snapshot <i>SNAPSHOT_ID</i> - specifies the snapshot-id of the region to dump.</p>
 <h3>devlink region read - Read from a specific region address for a given length</h3>
<p><i>DEV/REGION</i> - specifies the device and address-region to read from.</p>

<p>snapshot <i>SNAPSHOT_ID</i> - specifies the snapshot-id of the region to read.</p>

<p>address <i>ADDRESS</i> - specifies the address to read from.</p>

<p>length <i>LENGTH</i> - specifies the length of data to read.</p>
 <h2>EXAMPLES</h2>
<p>devlink region show</p>
<p>List available address regions and snapshot.</p>
<p>devlink region new pci/0000:00:05.0/cr-space</p>
<p>Create a new snapshot from cr-space address region from device pci/0000:00:05.0.</p>
<p>devlink region del pci/0000:00:05.0/cr-space snapshot 1</p>
<p>Delete snapshot id 1 from cr-space address region from device pci/0000:00:05.0.</p>
<p>devlink region dump pci/0000:00:05.0/cr-space snapshot 1</p>
<p>Dump the snapshot taken from cr-space address region with ID 1</p>
<p>devlink region read pci/0000:00:05.0/cr-space snapshot 1 address 0x10 length 16</p>
<p>Read from address 0x10, 16 Bytes of snapshot ID 1 taken from cr-space address region</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Alex Vesker &lt;valex@mellanox.com&gt;</p>
