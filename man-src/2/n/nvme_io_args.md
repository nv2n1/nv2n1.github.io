---
title: "nvme_io_args(2)"
name: "nvme_io_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_io_args/"
description: "struct nvme_io_args – Arguments for NVMe I/O commands"
---

<p>struct nvme_io_args – Arguments for NVMe I/O commands</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_io_args {
__u64 slba;
__u64 storage_tag;
__u32 *result;
void *data;
void *metadata;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
__u32 reftag;
__u32 data_len;
__u32 metadata_len;
__u16 nlb;
__u16 control;
__u16 apptag;
__u16 appmask;
__u16 dspec;
__u8 dsm;
__u8 rsvd1[1];
__u64 reftag_u64;
__u8 sts;
__u8 pif;
};</code></pre><h2>Members</h2>
<dl> 
<dt>slba</dt> 
<dd>Starting logical block</dd> 
<dt>storage_tag</dt> 
<dd>This filed specifies Variable Sized Expected Logical Block Storage Tag (ELBST) or Logical Block Storage Tag (LBST)</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>Pointer to user address of the data buffer</dd> 
<dt>metadata</dt> 
<dd>Pointer to user address of the metadata buffer</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_io_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>reftag</dt> 
<dd>This field specifies the variable sized Expected Initial Logical Block Reference Tag (EILBRT) or Initial Logical Block Reference Tag (ILBRT). Used only if the namespace is formatted to use end-to-end protection information.</dd> 
<dt>data_len</dt> 
<dd>Length of user buffer, <i>data</i>, in bytes</dd> 
<dt>metadata_len</dt> 
<dd>Length of user buffer, <i>metadata</i>, in bytes</dd> 
<dt>nlb</dt> 
<dd>Number of logical blocks to send (0's based value)</dd> 
<dt>control</dt> 
<dd>Command control flags, see <i>enum nvme_io_control_flags</i>.</dd> 
<dt>apptag</dt> 
<dd>This field specifies the Application Tag Mask expected value. Used only if the namespace is formatted to use end-to-end protection information.</dd> 
<dt>appmask</dt> 
<dd>This field specifies the Application Tag expected value. Used only if the namespace is formatted to use end-to-end protection information.</dd> 
<dt>dspec</dt> 
<dd>Directive specific value</dd> 
<dt>dsm</dt> 
<dd>Data set management attributes, see <i>enum nvme_io_dsm_flags</i></dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>reftag_u64</dt> 
<dd>This field specifies the variable sized Expected Initial Logical Block Reference Tag (EILBRT) or Initial Logical Block Reference Tag (ILBRT). It is the 8 byte version required for enhanced protection information. Used only if the namespace is formatted to use end-to-end protection information.</dd> 
<dt>sts</dt> 
<dd>Storage tag size in bits, set by namespace Extended LBA Format</dd> 
<dt>pif</dt> 
<dd>Protection information format, determines how variable sized storage_tag and reftag are put into dwords 2, 3, and 14. Set by namespace Extended LBA Format.</dd>
</dl>
