---
title: "systemd-storagetm.service(8)"
name: "systemd-storagetm-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-storagetm-service/"
description: "systemd-storagetm.service, systemd-storagetm – Exposes all local block devices as NVMe-TCP mass storage devices"
---

<p>systemd-storagetm.service, systemd-storagetm – Exposes all local block devices as NVMe-TCP mass storage devices</p> <h2>SYNOPSIS</h2>
<p>systemd-storagetm.service</p><p>/usr/lib/systemd/systemd-storagetm [OPTIONS...] [DEVICE]</p><h2>DESCRIPTION</h2>
<p>systemd-storagetm.service is a service that exposes all local block devices as NVMe-TCP mass storage devices. Its primary use-case is to be invoked by the storage-target-mode.target unit that can be booted into.</p>

<p><br/>
<b>Warning</b>
</p><p>The NVMe disks are currently exposed without authentication or encryption, in read/write mode. This means network peers may read from and write to the device without any restrictions. This functionality should hence only be used in a local setup.</p>
 <p>Note that to function properly networking must be configured too. The recommended mechanism to boot into a storage target mode is by adding &quot;rd.systemd.unit=storage-target-mode.target ip=link-local&quot; on the kernel command line. Note that &quot;ip=link-local&quot; only configures link-local IP, i.e. IPv4LL and IPv6LL, which means non-routable addresses. This is done for security reasons, so that only systems on the local link can access the devices. Use &quot;ip=dhcp&quot; to assign routable addresses too. For further details see <b>systemd-network-generator.service</b>(8).</p>
<p>Unless the <b>--all</b> switch is used expects one or more block devices or regular files to expose via NVMe-TCP as argument.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--nqn=</b></p>
<p>Takes a string. If specified configures the NVMe Qualified Name to use for the exposed NVMe-TCP mass storage devices. The NQN should follow the syntax described in <b>NVM Express Base Specification 2.0c</b>[1], section 4.5 &quot;NVMe Qualified Names&quot;. Note that the NQN specified here will be suffixed with a dot and the block device name before it is exposed on the NVMe target. If not specified, defaults to &quot;nqn.2023-10.io.systemd:storagetm.<i>ID</i>&quot;, where ID is replaced by a 128bit ID derived from <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5).</p><p>Added in version 255.</p> <p><b>--all</b>, <b>-a</b></p>
<p>If specified exposes all local block devices via NVMe-TCP, current and future (i.e. it watches block devices come and go and updates the NVMe-TCP list as needed). Note that by default any block devices that originate on the same block device as the block device backing the current root file system are excluded. If the switch is specified twice this safety mechanism is disabled.</p><p>Added in version 255.</p> <p><b>--list-devices</b></p>
<p>Show a list of candidate block devices this command may operate on. Specifically, this enumerates block devices currently present, and shows their device node paths along with any of their symlinks.</p><p>Added in version 257.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.special</b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>NVM Express Base Specification 2.0c</dd>
</dl>
<p>https://nvmexpress.org/wp-content/uploads/NVM-Express-Base-Specification-2.0c-2022.10.04-Ratified.pdf</p>
