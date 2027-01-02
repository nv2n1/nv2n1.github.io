---
title: "rte_pci_id(3)"
name: "rte_pci_id"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pci_id/"
description: "rte_pci_id"
---

<p>rte_pci_id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pci.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t class_id uint16_t vendor_id uint16_t device_id uint16_t subsystem_vendor_id uint16_t subsystem_device_id</p><h2>Detailed Description</h2>
<p>A structure describing an ID for a PCI driver. Each driver provides a table of these IDs for each device that it supports.</p>
<p>Definition at line <b>170</b> of file <b>rte_pci.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t class_id</h3>
<p>Class ID or RTE_CLASS_ANY_ID.</p>
<p>Definition at line <b>171</b> of file <b>rte_pci.h</b>.</p> <h3>uint16_t vendor_id</h3>
<p>Vendor ID or RTE_PCI_ANY_ID.</p>
<p>Definition at line <b>172</b> of file <b>rte_pci.h</b>.</p> <h3>uint16_t device_id</h3>
<p>Device ID or RTE_PCI_ANY_ID.</p>
<p>Definition at line <b>173</b> of file <b>rte_pci.h</b>.</p> <h3>uint16_t subsystem_vendor_id</h3>
<p>Subsystem vendor ID or RTE_PCI_ANY_ID.</p>
<p>Definition at line <b>174</b> of file <b>rte_pci.h</b>.</p> <h3>uint16_t subsystem_device_id</h3>
<p>Subsystem device ID or RTE_PCI_ANY_ID.</p>
<p>Definition at line <b>175</b> of file <b>rte_pci.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
