---
title: "rte_memseg_list(3)"
name: "rte_memseg_list"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_memseg_list/"
description: "rte_memseg_list"
---

<p>rte_memseg_list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_memory.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t page_sz int socket_id volatile uint32_t version size_t len unsigned int external unsigned int heap</p><h2>Detailed Description</h2>
<p>memseg list is a special case as we need to store a bunch of other data together with the array itself.</p>
<p>Definition at line <b>67</b> of file <b>rte_memory.h</b>.</p> <h2>Field Documentation</h2> <h3>void* base_va</h3>
<p>Base virtual address for this memseg list.</p>
<p>Definition at line <b>69</b> of file <b>rte_memory.h</b>.</p> <h3>uint64_t addr_64</h3>
<p>Makes sure addr is always 64-bits</p>
<p>Definition at line <b>71</b> of file <b>rte_memory.h</b>.</p> <h3>uint64_t page_sz</h3>
<p>Page size for all memsegs in this list.</p>
<p>Definition at line <b>74</b> of file <b>rte_memory.h</b>.</p> <h3>int socket_id</h3>
<p>Socket ID for all memsegs in this list.</p>
<p>Definition at line <b>75</b> of file <b>rte_memory.h</b>.</p> <h3>volatile uint32_t version</h3>
<p>version number for multiprocess sync.</p>
<p>Definition at line <b>76</b> of file <b>rte_memory.h</b>.</p> <h3>size_t len</h3>
<p>Length of memory area covered by this memseg list.</p>
<p>Definition at line <b>77</b> of file <b>rte_memory.h</b>.</p> <h3>unsigned int external</h3>
<p>1 if this list points to external memory</p>
<p>Definition at line <b>78</b> of file <b>rte_memory.h</b>.</p> <h3>unsigned int heap</h3>
<p>1 if this list points to a heap</p>
<p>Definition at line <b>79</b> of file <b>rte_memory.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
