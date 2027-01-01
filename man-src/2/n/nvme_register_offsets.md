---
title: "nvme_register_offsets(2)"
name: "nvme_register_offsets"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_register_offsets/"
description: "enum nvme_register_offsets – controller registers for all transports. This is the layout of BAR0/1 for PCIe, and properties for fabrics."
---

<p>enum nvme_register_offsets – controller registers for all transports. This is the layout of BAR0/1 for PCIe, and properties for fabrics.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_register_offsets { NVME_REG_CAP , NVME_REG_VS , NVME_REG_INTMS , NVME_REG_INTMC , NVME_REG_CC , NVME_REG_CSTS , NVME_REG_NSSR , NVME_REG_AQA , NVME_REG_ASQ , NVME_REG_ACQ , NVME_REG_CMBLOC , NVME_REG_CMBSZ , NVME_REG_BPINFO , NVME_REG_BPRSEL , NVME_REG_BPMBL , NVME_REG_CMBMSC , NVME_REG_CMBSTS , NVME_REG_CMBEBS , NVME_REG_CMBSWTP , NVME_REG_NSSD , NVME_REG_CRTO , NVME_REG_PMRCAP , NVME_REG_PMRCTL , NVME_REG_PMRSTS , NVME_REG_PMREBS , NVME_REG_PMRSWTP , NVME_REG_PMRMSCL , NVME_REG_PMRMSCU</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_REG_CAP</dt> 
<dd>Controller Capabilities</dd> 
<dt>NVME_REG_VS</dt> 
<dd>Version</dd> 
<dt>NVME_REG_INTMS</dt> 
<dd>Interrupt Mask Set</dd> 
<dt>NVME_REG_INTMC</dt> 
<dd>Interrupt Mask Clear</dd> 
<dt>NVME_REG_CC</dt> 
<dd>Controller Configuration</dd> 
<dt>NVME_REG_CSTS</dt> 
<dd>Controller Status</dd> 
<dt>NVME_REG_NSSR</dt> 
<dd>NVM Subsystem Reset</dd> 
<dt>NVME_REG_AQA</dt> 
<dd>Admin Queue Attributes</dd> 
<dt>NVME_REG_ASQ</dt> 
<dd>Admin SQ Base Address</dd> 
<dt>NVME_REG_ACQ</dt> 
<dd>Admin CQ Base Address</dd> 
<dt>NVME_REG_CMBLOC</dt> 
<dd>Controller Memory Buffer Location</dd> 
<dt>NVME_REG_CMBSZ</dt> 
<dd>Controller Memory Buffer Size</dd> 
<dt>NVME_REG_BPINFO</dt> 
<dd>Boot Partition Information</dd> 
<dt>NVME_REG_BPRSEL</dt> 
<dd>Boot Partition Read Select</dd> 
<dt>NVME_REG_BPMBL</dt> 
<dd>Boot Partition Memory Buffer Location</dd> 
<dt>NVME_REG_CMBMSC</dt> 
<dd>Controller Memory Buffer Memory Space Control</dd> 
<dt>NVME_REG_CMBSTS</dt> 
<dd>Controller Memory Buffer Status</dd> 
<dt>NVME_REG_CMBEBS</dt> 
<dd>Controller Memory Buffer Elasticity Buffer Size</dd> 
<dt>NVME_REG_CMBSWTP</dt> 
<dd>Controller Memory Buffer Sustained Write Throughput</dd> 
<dt>NVME_REG_NSSD</dt> 
<dd>NVM Subsystem Shutdown</dd> 
<dt>NVME_REG_CRTO</dt> 
<dd>Controller Ready Timeouts</dd> 
<dt>NVME_REG_PMRCAP</dt> 
<dd>Persistent Memory Capabilities</dd> 
<dt>NVME_REG_PMRCTL</dt> 
<dd>Persistent Memory Region Control</dd> 
<dt>NVME_REG_PMRSTS</dt> 
<dd>Persistent Memory Region Status</dd> 
<dt>NVME_REG_PMREBS</dt> 
<dd>Persistent Memory Region Elasticity Buffer Size</dd> 
<dt>NVME_REG_PMRSWTP</dt> 
<dd>Memory Region Sustained Write Throughput</dd> 
<dt>NVME_REG_PMRMSCL</dt> 
<dd>Persistent Memory Region Controller Memory Space Control Lower</dd> 
<dt>NVME_REG_PMRMSCU</dt> 
<dd>Persistent Memory Region Controller Memory Space Control Upper</dd>
</dl>
