---
title: "rte_bbdev_ops(3)"
name: "rte_bbdev_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_ops/"
description: "rte_bbdev_ops"
---

<p>rte_bbdev_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev_pmd.h&gt;</code></pre><h3>Data Fields</h3><p>rte_bbdev_setup_queues_t setup_queues rte_bbdev_intr_enable_t intr_enable rte_bbdev_start_t start rte_bbdev_stop_t stop rte_bbdev_close_t close rte_bbdev_info_get_t info_get rte_bbdev_stats_get_t stats_get rte_bbdev_stats_reset_t stats_reset rte_bbdev_queue_setup_t queue_setup rte_bbdev_queue_release_t queue_release rte_bbdev_queue_start_t queue_start rte_bbdev_queue_stop_t queue_stop rte_bbdev_queue_intr_enable_t queue_intr_enable rte_bbdev_queue_intr_disable_t queue_intr_disable rte_bbdev_queue_ops_dump_t queue_ops_dump</p><h2>Detailed Description</h2>
<p>Operations implemented by drivers. Fields marked as &quot;Required&quot; must be provided by a driver for a device to have basic functionality. &quot;Optional&quot; fields are for non-vital operations</p>
<p>Definition at line <b>148</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_bbdev_setup_queues_t</b> setup_queues</h3>
<p>Allocate and configure device memory. Optional.</p>
<p>Definition at line <b>150</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_intr_enable_t intr_enable</h3>
<p>Configure interrupts. Optional.</p>
<p>Definition at line <b>152</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_start_t start</h3>
<p>Start device. Optional.</p>
<p>Definition at line <b>154</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_stop_t stop</h3>
<p>Stop device. Optional.</p>
<p>Definition at line <b>156</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_close_t close</h3>
<p>Close device. Optional.</p>
<p>Definition at line <b>158</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_info_get_t info_get</h3>
<p>Get device info. Required.</p>
<p>Definition at line <b>161</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_stats_get_t stats_get</h3>
<p>Get device statistics. Optional.</p>
<p>Definition at line <b>163</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_stats_reset_t stats_reset</h3>
<p>Reset device statistics. Optional.</p>
<p>Definition at line <b>165</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_queue_setup_t queue_setup</h3>
<p>Set up a device queue. Required.</p>
<p>Definition at line <b>168</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_queue_release_t queue_release</h3>
<p>Release a queue. Required.</p>
<p>Definition at line <b>170</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_queue_start_t queue_start</h3>
<p>Start a queue. Optional.</p>
<p>Definition at line <b>172</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_queue_stop_t queue_stop</h3>
<p>Stop a queue pair. Optional.</p>
<p>Definition at line <b>174</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_queue_intr_enable_t queue_intr_enable</h3>
<p>Enable queue interrupt. Optional</p>
<p>Definition at line <b>177</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_queue_intr_disable_t queue_intr_disable</h3>
<p>Disable queue interrupt. Optional</p>
<p>Definition at line <b>179</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>rte_bbdev_queue_ops_dump_t queue_ops_dump</h3>
<p>Dump operations on the queue. Optional</p>
<p>Definition at line <b>181</b> of file <b>rte_bbdev_pmd.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
