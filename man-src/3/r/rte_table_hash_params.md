---
title: "rte_table_hash_params(3)"
name: "rte_table_hash_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_hash_params/"
description: "rte_table_hash_params"
---

<p>rte_table_hash_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_hash.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t key_size uint32_t key_offset uint8_t * key_mask uint32_t n_keys uint32_t n_buckets rte_table_hash_op_hash f_hash uint64_t seed</p><h2>Detailed Description</h2>
<p>Hash table parameters</p>
<p>Definition at line <b>63</b> of file <b>rte_table_hash.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Name</p>
<p>Definition at line <b>65</b> of file <b>rte_table_hash.h</b>.</p> <h3>uint32_t key_size</h3>
<p>Key size (number of bytes)</p>
<p>Definition at line <b>68</b> of file <b>rte_table_hash.h</b>.</p> <h3>uint32_t key_offset</h3>
<p>Byte offset within packet meta-data where the key is located</p>
<p>Definition at line <b>71</b> of file <b>rte_table_hash.h</b>.</p> <h3>uint8_t* key_mask</h3>
<p>Key mask</p>
<p>Definition at line <b>74</b> of file <b>rte_table_hash.h</b>.</p> <h3>uint32_t n_keys</h3>
<p>Number of keys</p>
<p>Definition at line <b>77</b> of file <b>rte_table_hash.h</b>.</p> <h3>uint32_t n_buckets</h3>
<p>Number of buckets</p>
<p>Definition at line <b>80</b> of file <b>rte_table_hash.h</b>.</p> <h3><b>rte_table_hash_op_hash</b> f_hash</h3>
<p>Hash function</p>
<p>Definition at line <b>83</b> of file <b>rte_table_hash.h</b>.</p> <h3>uint64_t seed</h3>
<p>Seed value for the hash function</p>
<p>Definition at line <b>86</b> of file <b>rte_table_hash.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
