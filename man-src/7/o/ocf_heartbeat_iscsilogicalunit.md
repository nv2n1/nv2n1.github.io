---
title: "ocf_heartbeat_iscsilogicalunit(7)"
name: "ocf_heartbeat_iscsilogicalunit"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_iscsilogicalunit/"
description: "ocf_heartbeat_iSCSILogicalUnit – Manages iSCSI Logical Units (LUs)"
---

<p>ocf_heartbeat_iSCSILogicalUnit – Manages iSCSI Logical Units (LUs)</p> <h2>SYNOPSIS</h2>
<pre><code>iSCSILogicalUnit [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Manages iSCSI Logical Unit. An iSCSI Logical unit is a subdivision of an SCSI Target, exported via a daemon that speaks the iSCSI protocol.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>implementation</b></p>
<p>The iSCSI target daemon implementation. Must be one of &quot;iet&quot;, &quot;tgt&quot;, &quot;lio&quot;, &quot;lio-t&quot;, or &quot;scst&quot;. If unspecified, an implementation is selected based on the availability of management utilities, with &quot;iet&quot; being tried first, then &quot;tgt&quot;, then &quot;lio&quot;, then &quot;lio-t&quot;, then &quot;scst&quot;.</p><p>(optional, string, no default)</p> <p><b>target_iqn</b></p>
<p>The iSCSI Qualified Name (IQN) that this Logical Unit belongs to.</p><p>(required, string, no default)</p> <p><b>lun</b></p>
<p>The Logical Unit number (LUN) exposed to initiators.</p><p>(required, integer, no default)</p> <p><b>path</b></p>
<p>The path to the block device exposed. Some implementations allow this to be a regular file, too.</p><p>(required, string, no default)</p> <p><b>scsi_id</b></p>
<p>The SCSI ID to be configured for this Logical Unit. The default is the resource name, truncated to 24 bytes.</p><p>(unique, optional, string, default &quot;RESOURCE_ID&quot;)</p> <p><b>scsi_sn</b></p>
<p>The SCSI serial number to be configured for this Logical Unit. The default is a hash of the resource name, truncated to 8 bytes, meaning 26 hex characters. If you are using XenServer with multipath as iSCSI client, you MUST make sure this value is set, or else XenServer multipath will not be able to access the LUN</p><p>(unique, optional, string, default &quot;b3a49b7f&quot;)</p> <p><b>emulate_tpu</b></p>
<p>The SCSI UNMAP command to be configured for this Logical Unit. Setting this integer to 1 will enable TPU IOCTL emulation.</p><p>(optional, integer, no default)</p> <p><b>emulate_3pc</b></p>
<p>The SCSI EXTENDED COPY command to be configured for this Logical Unit. Setting this integer to 1 will enable 3PC IOCTL emulation.</p><p>(optional, integer, no default)</p> <p><b>emulate_caw</b></p>
<p>The SCSI Compare and Write command to be configured for this Logical Unit. Setting this integer to 1 will enable CAW IOCTL emulation.</p><p>(optional, integer, no default)</p> <p><b>vendor_id</b></p>
<p>The SCSI vendor ID to be configured for this Logical Unit.</p><p>(optional, string, no default)</p> <p><b>product_id</b></p>
<p>The SCSI product ID to be configured for this Logical Unit.</p><p>(optional, string, no default)</p> <p><b>tgt_bstype</b></p>
<p>TGT specific backing store type. If you want to use aio, make sure your tgtadm is built against libaio. See tgtadm(8).</p><p>(optional, string, no default)</p> <p><b>tgt_bsoflags</b></p>
<p>TGT specific backing store open flags (direct|sync). See tgtadm(8).</p><p>(optional, string, no default)</p> <p><b>tgt_bsopts</b></p>
<p>TGT specific backing store options. See tgtadm(8).</p><p>(optional, string, no default)</p> <p><b>tgt_device_type</b></p>
<p>TGT specific device type. See tgtadm(8).</p><p>(optional, string, no default)</p> <p><b>additional_parameters</b></p>
<p>Additional LU parameters. A space-separated list of &quot;name=value&quot; pairs which will be passed through to the iSCSI daemon's management interface. The supported parameters are implementation dependent. Neither the name nor the value may contain whitespace.</p><p>(optional, string, no default)</p> <p><b>allowed_initiators</b></p>
<p>Allowed initiators. A space-separated list of initiators allowed to connect to this lun. Initiators may be listed in any syntax the target implementation allows. If this parameter is empty or not set, access to this lun will not be allowed from any initiator, if target is not in demo mode.</p><p>This parameter is only necessary when using LIO.</p>
<p>(optional, string, no default)</p> <p><b>lio_iblock</b></p>
<p>LIO iblock device name, a number starting from 0.</p><p>Using distinct values here avoids a warning in LIO &quot;LEGACY: SHARED HBA&quot;; and it is necessary when using multiple LUNs started at the same time (eg. on node failover) to prevent a race condition in tcm_core on mkdir() in /sys/kernel/config/target/core/.</p>
<p>(optional, integer, default 0)</p> <p><b>liot_bstype</b></p>
<p>LIO-T specific backing store type. If you want to use aio, set this to 'block'. If you want to use async IO, set this to 'fileio'. Async I/O works also with block devices, however - you need to understand the consequences. See <a href="/docs/linux/man/8-targetcli/">targetcli</a>(8). If using file backend, you need to create this file in advance. If you want to use SCSI Passthrough, set this to 'pscsi'. Do not use PSCSI unless you know exactly how it will be used.</p><p>(optional, string, default &quot;block&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 10s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 10s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a iSCSILogicalUnit resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_iSCSILogicalUnit ocf:heartbeat:iSCSILogicalUnit \
  params \
    target_iqn=<i>string</i> \
    lun=<i>integer</i> \
    path=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a iSCSILogicalUnit resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_iSCSILogicalUnit ocf:heartbeat:iSCSILogicalUnit \
  target_iqn=<i>string</i> \
  lun=<i>integer</i> \
  path=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
