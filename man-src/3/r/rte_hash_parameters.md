---
title: "rte_hash_parameters(3)"
name: "rte_hash_parameters"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_hash_parameters/"
description: "rte_hash_parameters"
---

<p>rte_hash_parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_hash.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t entries uint32_t reserved uint32_t key_len rte_hash_function hash_func uint32_t hash_func_init_val int socket_id uint8_t extra_flag</p><h2>Detailed Description</h2>
<p>Parameters used when creating the hash table.</p>
<p>Definition at line <b>82</b> of file <b>rte_hash.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Name of the hash.</p>
<p>Definition at line <b>83</b> of file <b>rte_hash.h</b>.</p> <h3>uint32_t entries</h3>
<p>Total hash table entries.</p>
<p>Definition at line <b>84</b> of file <b>rte_hash.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Unused field. Should be set to 0</p>
<p>Definition at line <b>85</b> of file <b>rte_hash.h</b>.</p> <h3>uint32_t key_len</h3>
<p>Length of hash key.</p>
<p>Definition at line <b>86</b> of file <b>rte_hash.h</b>.</p> <h3><b>rte_hash_function</b> hash_func</h3>
<p>Primary Hash function used to calculate hash.</p>
<p>Definition at line <b>87</b> of file <b>rte_hash.h</b>.</p> <h3>uint32_t hash_func_init_val</h3>
<p>Init value used by hash_func.</p>
<p>Definition at line <b>88</b> of file <b>rte_hash.h</b>.</p> <h3>int socket_id</h3>
<p>NUMA Socket ID for memory.</p>
<p>Definition at line <b>89</b> of file <b>rte_hash.h</b>.</p> <h3>uint8_t extra_flag</h3>
<p>Indicate if additional parameters are present.</p>
<p>Definition at line <b>90</b> of file <b>rte_hash.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
