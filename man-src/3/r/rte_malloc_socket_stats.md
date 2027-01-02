---
title: "rte_malloc_socket_stats(3)"
name: "rte_malloc_socket_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_malloc_socket_stats/"
description: "rte_malloc_socket_stats"
---

<p>rte_malloc_socket_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_malloc.h&gt;</code></pre><h3>Data Fields</h3><p>size_t heap_totalsz_bytes size_t heap_freesz_bytes size_t greatest_free_size unsigned free_count unsigned alloc_count size_t heap_allocsz_bytes</p><h2>Detailed Description</h2>
<p>Structure to hold heap statistics obtained from rte_malloc_get_socket_stats function.</p>
<p>Definition at line <b>25</b> of file <b>rte_malloc.h</b>.</p> <h2>Field Documentation</h2> <h3>size_t heap_totalsz_bytes</h3>
<p>Total bytes on heap</p>
<p>Definition at line <b>26</b> of file <b>rte_malloc.h</b>.</p> <h3>size_t heap_freesz_bytes</h3>
<p>Total free bytes on heap</p>
<p>Definition at line <b>27</b> of file <b>rte_malloc.h</b>.</p> <h3>size_t greatest_free_size</h3>
<p>Size in bytes of largest free block</p>
<p>Definition at line <b>28</b> of file <b>rte_malloc.h</b>.</p> <h3>unsigned free_count</h3>
<p>Number of free elements on heap</p>
<p>Definition at line <b>29</b> of file <b>rte_malloc.h</b>.</p> <h3>unsigned alloc_count</h3>
<p>Number of allocated elements on heap</p>
<p>Definition at line <b>30</b> of file <b>rte_malloc.h</b>.</p> <h3>size_t heap_allocsz_bytes</h3>
<p>Total allocated bytes on heap</p>
<p>Definition at line <b>31</b> of file <b>rte_malloc.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
