---
title: "nvme_id_ctrl_oncs(2)"
name: "nvme_id_ctrl_oncs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_oncs/"
description: "enum nvme_id_ctrl_oncs – This field indicates the optional NVM commands and features supported by the controller."
---

<p>enum nvme_id_ctrl_oncs – This field indicates the optional NVM commands and features supported by the controller.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_oncs { NVME_CTRL_ONCS_COMPARE , NVME_CTRL_ONCS_WRITE_UNCORRECTABLE , NVME_CTRL_ONCS_DSM , NVME_CTRL_ONCS_WRITE_ZEROES , NVME_CTRL_ONCS_SAVE_FEATURES , NVME_CTRL_ONCS_RESERVATIONS , NVME_CTRL_ONCS_TIMESTAMP , NVME_CTRL_ONCS_VERIFY , NVME_CTRL_ONCS_COPY , NVME_CTRL_ONCS_COPY_SINGLE_ATOMICITY , NVME_CTRL_ONCS_ALL_FAST_COPY , NVME_CTRL_ONCS_WRITE_ZEROES_DEALLOCATE , NVME_CTRL_ONCS_NAMESPACE_ZEROES</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_ONCS_COMPARE</dt> 
<dd>If set, then the controller supports the Compare command.</dd> 
<dt>NVME_CTRL_ONCS_WRITE_UNCORRECTABLE</dt> 
<dd>If set, then the controller supports the Write Uncorrectable command.</dd> 
<dt>NVME_CTRL_ONCS_DSM</dt> 
<dd>If set, then the controller supports the Dataset Management command.</dd> 
<dt>NVME_CTRL_ONCS_WRITE_ZEROES</dt> 
<dd>If set, then the controller supports the Write Zeroes command.</dd> 
<dt>NVME_CTRL_ONCS_SAVE_FEATURES</dt> 
<dd>If set, then the controller supports the Save field set to a non-zero value in the Set Features command and the Select field set to a non-zero value in the Get Features command.</dd> 
<dt>NVME_CTRL_ONCS_RESERVATIONS</dt> 
<dd>If set, then the controller supports reservations.</dd> 
<dt>NVME_CTRL_ONCS_TIMESTAMP</dt> 
<dd>If set, then the controller supports the Timestamp feature.</dd> 
<dt>NVME_CTRL_ONCS_VERIFY</dt> 
<dd>If set, then the controller supports the Verify command.</dd> 
<dt>NVME_CTRL_ONCS_COPY</dt> 
<dd>If set, then the controller supports the copy command.</dd> 
<dt>NVME_CTRL_ONCS_COPY_SINGLE_ATOMICITY</dt> 
<dd>If set, then the write portion of a Copy command is performed as a single write command to which the same atomicity requirements that apply to a write command apply.</dd> 
<dt>NVME_CTRL_ONCS_ALL_FAST_COPY</dt> 
<dd>If set, then all copy operations for the Copy command are fast copy operations.</dd> 
<dt>NVME_CTRL_ONCS_WRITE_ZEROES_DEALLOCATE</dt> 
<dd>If MAXWZD bit set, then the maximum data size for Write Zeroes command depends on the value of the Deallocate bit in the Write Zeroes command and the value in the WZDSL field in the I/O Command Set specific Identify Controller data structure.</dd> 
<dt>NVME_CTRL_ONCS_NAMESPACE_ZEROES</dt> 
<dd>If NSZS bit set, then the controller supports the Namespace Zeroes (NSZ) bit in the NVM Command Set Write Zeroes command.</dd>
</dl>
