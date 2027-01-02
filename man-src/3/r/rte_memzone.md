---
title: "rte_memzone(3)"
name: "rte_memzone"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_memzone/"
description: "rte_memzone"
---

<p>rte_memzone</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_memzone.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_MEMZONE_NAMESIZE] rte_iova_t iova size_t len uint64_t hugepage_sz int32_t socket_id uint32_t flags</p><h2>Detailed Description</h2>
<p>A structure describing a memzone, which is a contiguous portion of physical memory identified by a name.</p>
<p>Definition at line <b>48</b> of file <b>rte_memzone.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_MEMZONE_NAMESIZE</b>]</h3>
<p>Name of the memory zone.</p>
<p>Definition at line <b>51</b> of file <b>rte_memzone.h</b>.</p> <h3><b>rte_iova_t</b> iova</h3>
<p>Start IO address.</p>
<p>Definition at line <b>53</b> of file <b>rte_memzone.h</b>.</p> <h3>void* addr</h3>
<p>Start virtual address.</p>
<p>Definition at line <b>55</b> of file <b>rte_memzone.h</b>.</p> <h3>uint64_t addr_64</h3>
<p>Makes sure addr is always 64-bits</p>
<p>Definition at line <b>56</b> of file <b>rte_memzone.h</b>.</p> <h3>size_t len</h3>
<p>Length of the memzone.</p>
<p>Definition at line <b>58</b> of file <b>rte_memzone.h</b>.</p> <h3>uint64_t hugepage_sz</h3>
<p>The page size of underlying memory</p>
<p>Definition at line <b>60</b> of file <b>rte_memzone.h</b>.</p> <h3>int32_t socket_id</h3>
<p>NUMA socket ID.</p>
<p>Definition at line <b>62</b> of file <b>rte_memzone.h</b>.</p> <h3>uint32_t flags</h3>
<p>Characteristics of this memzone.</p>
<p>Definition at line <b>64</b> of file <b>rte_memzone.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
