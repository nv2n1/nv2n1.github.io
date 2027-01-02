---
title: "rte_gpu_info(3)"
name: "rte_gpu_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gpu_info/"
description: "rte_gpu_info"
---

<p>rte_gpu_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gpudev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint64_t context int16_t dev_id int16_t parent uint32_t processor_count size_t total_memory size_t page_size int16_t numa_node</p><h2>Detailed Description</h2>
<p>Store device info.</p>
<p>Definition at line <b>49</b> of file <b>rte_gpudev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Unique identifier name.</p>
<p>Definition at line <b>51</b> of file <b>rte_gpudev.h</b>.</p> <h3>uint64_t context</h3>
<p>Opaque handler of the device context.</p>
<p>Definition at line <b>53</b> of file <b>rte_gpudev.h</b>.</p> <h3>int16_t dev_id</h3>
<p>Device ID.</p>
<p>Definition at line <b>55</b> of file <b>rte_gpudev.h</b>.</p> <h3>int16_t parent</h3>
<p>ID of the parent device, RTE_GPU_ID_NONE if no parent</p>
<p>Definition at line <b>57</b> of file <b>rte_gpudev.h</b>.</p> <h3>uint32_t processor_count</h3>
<p>Total processors available on device.</p>
<p>Definition at line <b>59</b> of file <b>rte_gpudev.h</b>.</p> <h3>size_t total_memory</h3>
<p>Total memory available on device.</p>
<p>Definition at line <b>61</b> of file <b>rte_gpudev.h</b>.</p> <h3>size_t page_size</h3>
<p>GPU memory page size.</p>
<p>Definition at line <b>63</b> of file <b>rte_gpudev.h</b>.</p> <h3>int16_t numa_node</h3>
<p>Local NUMA memory ID. -1 if unknown.</p>
<p>Definition at line <b>65</b> of file <b>rte_gpudev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
