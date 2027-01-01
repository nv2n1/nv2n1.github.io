---
title: "nvme_mi_resp_status(2)"
name: "nvme_mi_resp_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_resp_status/"
description: "enum nvme_mi_resp_status – values for the response status field"
---

<p>enum nvme_mi_resp_status – values for the response status field</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_resp_status { NVME_MI_RESP_SUCCESS , NVME_MI_RESP_MPR , NVME_MI_RESP_INTERNAL_ERR , NVME_MI_RESP_INVALID_OPCODE , NVME_MI_RESP_INVALID_PARAM , NVME_MI_RESP_INVALID_CMD_SIZE , NVME_MI_RESP_INVALID_INPUT_SIZE , NVME_MI_RESP_ACCESS_DENIED , NVME_MI_RESP_VPD_UPDATES_EXCEEDED , NVME_MI_RESP_PCIE_INACCESSIBLE , NVME_MI_RESP_MEB_SANITIZED , NVME_MI_RESP_ENC_SERV_FAILURE , NVME_MI_RESP_ENC_SERV_XFER_FAILURE , NVME_MI_RESP_ENC_FAILURE , NVME_MI_RESP_ENC_XFER_REFUSED , NVME_MI_RESP_ENC_FUNC_UNSUP , NVME_MI_RESP_ENC_SERV_UNAVAIL , NVME_MI_RESP_ENC_DEGRADED , NVME_MI_RESP_SANITIZE_IN_PROGRESS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_RESP_SUCCESS</dt> 
<dd>success</dd> 
<dt>NVME_MI_RESP_MPR</dt> 
<dd>More Processing Required</dd> 
<dt>NVME_MI_RESP_INTERNAL_ERR</dt> 
<dd>Internal Error</dd> 
<dt>NVME_MI_RESP_INVALID_OPCODE</dt> 
<dd>Invalid command opcode</dd> 
<dt>NVME_MI_RESP_INVALID_PARAM</dt> 
<dd>Invalid command parameter</dd> 
<dt>NVME_MI_RESP_INVALID_CMD_SIZE</dt> 
<dd>Invalid command size</dd> 
<dt>NVME_MI_RESP_INVALID_INPUT_SIZE</dt> 
<dd>Invalid command input data size</dd> 
<dt>NVME_MI_RESP_ACCESS_DENIED</dt> 
<dd>Access Denied</dd> 
<dt>NVME_MI_RESP_VPD_UPDATES_EXCEEDED</dt> 
<dd>More VPD updates than allowed</dd> 
<dt>NVME_MI_RESP_PCIE_INACCESSIBLE</dt> 
<dd>PCIe functionality currently unavailable</dd> 
<dt>NVME_MI_RESP_MEB_SANITIZED</dt> 
<dd>MEB has been cleared due to sanitize</dd> 
<dt>NVME_MI_RESP_ENC_SERV_FAILURE</dt> 
<dd>Enclosure services process failed</dd> 
<dt>NVME_MI_RESP_ENC_SERV_XFER_FAILURE</dt> 
<dd>Transfer with enclosure services failed</dd> 
<dt>NVME_MI_RESP_ENC_FAILURE</dt> 
<dd>Unreoverable enclosure failure</dd> 
<dt>NVME_MI_RESP_ENC_XFER_REFUSED</dt> 
<dd>Enclosure services transfer refused</dd> 
<dt>NVME_MI_RESP_ENC_FUNC_UNSUP</dt> 
<dd>Unsupported enclosure services function</dd> 
<dt>NVME_MI_RESP_ENC_SERV_UNAVAIL</dt> 
<dd>Enclosure services unavailable</dd> 
<dt>NVME_MI_RESP_ENC_DEGRADED</dt> 
<dd>Noncritical failure detected by enc. services</dd> 
<dt>NVME_MI_RESP_SANITIZE_IN_PROGRESS</dt> 
<dd>Command prohibited during sanitize</dd>
</dl>
