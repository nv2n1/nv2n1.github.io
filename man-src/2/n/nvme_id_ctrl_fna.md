---
title: "nvme_id_ctrl_fna(2)"
name: "nvme_id_ctrl_fna"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_fna/"
description: "enum nvme_id_ctrl_fna – This field indicates attributes for the Format NVM command."
---

<p>enum nvme_id_ctrl_fna – This field indicates attributes for the Format NVM command.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_fna { NVME_CTRL_FNA_FMT_ALL_NS_SHIFT , NVME_CTRL_FNA_SEC_ALL_NS_SHIFT , NVME_CTRL_FNA_CES_SHIFT , NVME_CTRL_FNA_NSID_ALL_F_SHIFT , NVME_CTRL_FNA_FMT_ALL_NS_MASK , NVME_CTRL_FNA_SEC_ALL_NS_MASK , NVME_CTRL_FNA_CES_MASK , NVME_CTRL_FNA_NSID_ALL_F_MASK , NVME_CTRL_FNA_FMT_ALL_NAMESPACES , NVME_CTRL_FNA_SEC_ALL_NAMESPACES , NVME_CTRL_FNA_CRYPTO_ERASE , NVME_CTRL_FNA_NSID_FFFFFFFF</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_FNA_FMT_ALL_NS_SHIFT</dt> 
<dd>Shift amount to get the format applied to all namespaces</dd> 
<dt>NVME_CTRL_FNA_SEC_ALL_NS_SHIFT</dt> 
<dd>Shift amount to get the secure erase applied to all namespaces</dd> 
<dt>NVME_CTRL_FNA_CES_SHIFT</dt> 
<dd>Shift amount to get the cryptographic erase supported</dd> 
<dt>NVME_CTRL_FNA_NSID_ALL_F_SHIFT</dt> 
<dd>Shift amount to get the format supported an NSID FFFFFFFFh</dd> 
<dt>NVME_CTRL_FNA_FMT_ALL_NS_MASK</dt> 
<dd>Mask to get the format applied to all namespaces</dd> 
<dt>NVME_CTRL_FNA_SEC_ALL_NS_MASK</dt> 
<dd>Mask to get the secure erase applied to all namespaces</dd> 
<dt>NVME_CTRL_FNA_CES_MASK</dt> 
<dd>Mask to get the cryptographic erase supported</dd> 
<dt>NVME_CTRL_FNA_NSID_ALL_F_MASK</dt> 
<dd>Mask to get the format supported an NSID FFFFFFFFh</dd> 
<dt>NVME_CTRL_FNA_FMT_ALL_NAMESPACES</dt> 
<dd>If set, then all namespaces in an NVM subsystem shall be configured with the same attributes and a format (excluding secure erase) of any namespace results in a format of all namespaces in an NVM subsystem. If cleared, then the controller supports format on a per namespace basis.</dd> 
<dt>NVME_CTRL_FNA_SEC_ALL_NAMESPACES</dt> 
<dd>If set, then any secure erase performed as part of a format operation results in a secure erase of all namespaces in the NVM subsystem. If cleared, then any secure erase performed as part of a format results in a secure erase of the particular namespace specified.</dd> 
<dt>NVME_CTRL_FNA_CRYPTO_ERASE</dt> 
<dd>If set, then cryptographic erase is supported. If cleared, then cryptographic erase is not supported.</dd> 
<dt>NVME_CTRL_FNA_NSID_FFFFFFFF</dt> 
<dd>If set, then format does not support nsid value set to FFFFFFFFh. If cleared, format supports nsid value set to FFFFFFFFh.</dd>
</dl>
