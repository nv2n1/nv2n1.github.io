---
title: "nvme_st_curr_op(2)"
name: "nvme_st_curr_op"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_st_curr_op/"
description: "enum nvme_st_curr_op – Current Device Self-Test Operation"
---

<p>enum nvme_st_curr_op – Current Device Self-Test Operation</p> <h2>SYNOPSIS</h2>
<p>enum nvme_st_curr_op { NVME_ST_CURR_OP_NOT_RUNNING , NVME_ST_CURR_OP_SHORT , NVME_ST_CURR_OP_EXTENDED , NVME_ST_CURR_OP_VS , NVME_ST_CURR_OP_RESERVED , NVME_ST_CURR_OP_MASK , NVME_ST_CURR_OP_CMPL_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_ST_CURR_OP_NOT_RUNNING</dt> 
<dd>No device self-test operation in progress.</dd> 
<dt>NVME_ST_CURR_OP_SHORT</dt> 
<dd>Short device self-test operation in progress.</dd> 
<dt>NVME_ST_CURR_OP_EXTENDED</dt> 
<dd>Extended device self-test operation in progress.</dd> 
<dt>NVME_ST_CURR_OP_VS</dt> 
<dd>Vendor specific.</dd> 
<dt>NVME_ST_CURR_OP_RESERVED</dt> 
<dd>Reserved.</dd> 
<dt>NVME_ST_CURR_OP_MASK</dt> 
<dd>Mask to get the current operation value from the <i>struct nvme_self_test_log</i>.current_operation field.</dd> 
<dt>NVME_ST_CURR_OP_CMPL_MASK</dt> 
<dd>Mask to get the current operation completion value from the <i>struct nvme_self_test_log</i>.completion field.</dd>
</dl>
