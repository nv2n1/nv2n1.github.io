---
title: "ctl(4)"
name: "ctl"
section: "4"
letter: "c"
url: "/docs/linux/man/4-ctl/"
description: "ctl – CAM Target Layer"
---

<p><code>ctl</code> – CAM Target Layer</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ctl</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ctl_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ctl</code> subsystem provides SCSI target devices emulation. It supports features such as:</p>

<ul> <li>Disk, CD-ROM and processor device emulation</li> <li>Tagged queueing</li> <li>SCSI task attribute support (ordered, head of queue, simple tags)</li> <li>SCSI implicit command ordering support</li> <li>Full task management support (abort, query, reset, etc.)</li> <li>Support for multiple ports, initiators, targets and backing stores</li> <li>Support for VMWare VAAI and Microsoft ODX offload (COMPARE AND WRITE, XCOPY, POPULATE TOKEN/WRITE USING TOKEN, WRITE SAME and UNMAP)</li> <li>Persistent reservation support</li> <li>Extensive VPD/mode/log pages support</li> <li>Featured error reporting, error injection and basic SMART support</li> <li>High Availability clustering support with ALUA</li> <li>All I/O handled in-kernel, no userland context switch overhead</li>
</ul>
<p>The <code>ctl</code> subsystem includes multiple frontends to provide access using different transport protocols and implementations:</p>
<dl> 
<dt>camsim</dt> 
<dd>Provides access for local system via virtual initiator mode CAM(4) SIM.</dd> 
<dt>camtgt</dt> 
<dd>Provides access for remote systems via target mode CAM(4) SIMs, such as Fibre Channel isp(4) and mpt(4).</dd> 
<dt>cfumass</dt> 
<dd>Provides access for remote systems via USB Mass Storage Class Bulk Only (BBB) Transport.</dd> 
<dt>ha</dt> 
<dd>Internal frontend used to receive requests from other node ports in High Availability cluster.</dd> 
<dt>ioctl</dt> 
<dd>Provides access for local user-level applications via <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) based API.</dd> 
<dt>iscsi</dt> 
<dd>Provides access for remote systems via the iSCSI protocol using cfiscsi(4).</dd> 
<dt>tpc</dt> 
<dd>Internal frontend used to receive requests from Third Party Copy engine, implementing copy offload operations.</dd>
</dl>
<p>The <code>ctl</code> subsystem includes two backends to create logical units using different kinds of backing stores:</p>
<dl> 
<dt>block</dt> 
<dd>Stores data in ZFS ZVOLs, files or raw block devices.</dd> 
<dt>ramdisk</dt> 
<dd>Stores data in RAM, that makes it mostly useful for performance testing. Depending on configured capacity can work as black hole, thin or thick provisioned disk.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>kern.cam.ctl.debug</var></dt> 
<dd>Bit mask of enabled CTL log levels: <dl> 
<dt>1</dt> 
<dd>log commands with errors;</dd> 
<dt>2</dt> 
<dd>log all commands;</dd> 
<dt>4</dt> 
<dd>log data for commands other then READ/WRITE.</dd> </dl> Defaults to 0.</dd> 
<dt><var>kern.cam.ctl.ha_id</var></dt> 
<dd>Specifies unique position of this node within High Availability cluster. Default is 0 -- no HA, 1 and 2 -- HA enabled at specified position.</dd> 
<dt><var>kern.cam.ctl.ha_mode</var></dt> 
<dd>Specifies High Availability cluster operation mode: <dl> 
<dt>0</dt> 
<dd>Active/Standby -- primary node has backend access and processes requests, while secondary can only do basic LUN discovery and reservation;</dd> 
<dt>1</dt> 
<dd>Active/Active -- both nodes have backend access and process requests, while secondary node synchronizes processing with primary one;</dd> 
<dt>2</dt> 
<dd>Active/Active -- primary node has backend access and processes requests, while secondary node forwards all requests and data to primary one;</dd> </dl> All above modes require established connection between HA cluster nodes. If connection is not configured, secondary node will report Unavailable state; if configured but not established -- Transitioning state. Defaults to 0.</dd> 
<dt><var>kern.cam.ctl.ha_peer</var></dt> 
<dd>String value, specifying method to establish connection to peer HA node. Can be &quot;listen IP:port&quot;, &quot;connect IP:port&quot; or empty.</dd> 
<dt><var>kern.cam.ctl.ha_link</var></dt> 
<dd>Reports present state of connection between HA cluster nodes: <dl> 
<dt>0</dt> 
<dd>not configured;</dd> 
<dt>1</dt> 
<dd>configured but not established;</dd> 
<dt>2</dt> 
<dd>established.</dd> </dl> </dd> 
<dt><var>kern.cam.ctl.ha_role</var></dt> 
<dd>Specifies default role of this node: <dl> 
<dt>0</dt> 
<dd>primary;</dd> 
<dt>1</dt> 
<dd>secondary.</dd> </dl> This role can be overridden on per-LUN basis using &quot;ha_role&quot; LUN option, so that for one LUN one node is primary, while for another -- another. Role change from primary to secondary for HA modes 0 and 2 closes backends, the opposite change -- opens. If there is no primary node (both nodes are secondary, or secondary node has no connection to primary one), secondary node(s) report Transitioning state. State with two primary nodes is illegal (split brain condition).</dd>
</dl> <h2>TUNABLE VARIABLES</h2>
<p>The following variables are available as loader(8) tunables:</p>
<dl> 
<dt><var>kern.cam.ctl.max_luns</var></dt> 
<dd>Specifies the maximum number of LUNs we support, must be a power of 2. The default value is 1024.</dd> 
<dt><var>kern.cam.ctl.max_ports</var></dt> 
<dd>Specifies the maximum number of ports we support, must be a power of 2. The default value is 256.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cfiscsi(4), cfumass(4), ctladm(8), ctld(8), ctlstat(8)</p> <h2>HISTORY</h2>
<p>The <code>ctl</code> subsystem first appeared in FreeBSD 9.1.</p> <h2>AUTHORS</h2>
<p>The <code>ctl</code> subsystem was originally written by Kenneth Merry &lt;<a href="mailto:ken@FreeBSD.org">ken@FreeBSD.org</a>&gt;. Later work was done by <br/> Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;.</p>
