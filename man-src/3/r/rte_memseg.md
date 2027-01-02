---
title: "rte_memseg(3)"
name: "rte_memseg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_memseg/"
description: "rte_memseg"
---

<p>rte_memseg</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_memory.h&gt;</code></pre><h3>Data Fields</h3><p>rte_iova_t iova size_t len uint64_t hugepage_sz int32_t socket_id uint32_t nchannel uint32_t nrank uint32_t flags</p><h2>Detailed Description</h2>
<p>Physical memory segment descriptor.</p>
<p>Definition at line <b>49</b> of file <b>rte_memory.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_iova_t</b> iova</h3>
<p>Start IO address.</p>
<p>Definition at line <b>50</b> of file <b>rte_memory.h</b>.</p> <h3>void* addr</h3>
<p>Start virtual address.</p>
<p>Definition at line <b>52</b> of file <b>rte_memory.h</b>.</p> <h3>uint64_t addr_64</h3>
<p>Makes sure addr is always 64 bits</p>
<p>Definition at line <b>53</b> of file <b>rte_memory.h</b>.</p> <h3>size_t len</h3>
<p>Length of the segment.</p>
<p>Definition at line <b>55</b> of file <b>rte_memory.h</b>.</p> <h3>uint64_t hugepage_sz</h3>
<p>The pagesize of underlying memory</p>
<p>Definition at line <b>56</b> of file <b>rte_memory.h</b>.</p> <h3>int32_t socket_id</h3>
<p>NUMA socket ID.</p>
<p>Definition at line <b>57</b> of file <b>rte_memory.h</b>.</p> <h3>uint32_t nchannel</h3>
<p>Number of channels.</p>
<p>Definition at line <b>58</b> of file <b>rte_memory.h</b>.</p> <h3>uint32_t nrank</h3>
<p>Number of ranks.</p>
<p>Definition at line <b>59</b> of file <b>rte_memory.h</b>.</p> <h3>uint32_t flags</h3>
<p>Memseg-specific flags</p>
<p>Definition at line <b>60</b> of file <b>rte_memory.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
