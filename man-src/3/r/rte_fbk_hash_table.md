---
title: "rte_fbk_hash_table(3)"
name: "rte_fbk_hash_table"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fbk_hash_table/"
description: "rte_fbk_hash_table"
---

<p>rte_fbk_hash_table</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_fbk_hash.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_FBK_HASH_NAMESIZE] uint32_t entries uint32_t entries_per_bucket uint32_t used_entries uint32_t bucket_mask uint32_t bucket_shift rte_fbk_hash_fn hash_func uint32_t init_val union rte_fbk_hash_entry t []</p><h2>Detailed Description</h2>
<p>The four-byte key hash table structure.</p>
<p>Definition at line <b>70</b> of file <b>rte_fbk_hash.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_FBK_HASH_NAMESIZE</b>]</h3>
<p>Name of the hash.</p>
<p>Definition at line <b>71</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t entries</h3>
<p>Total number of entries.</p>
<p>Definition at line <b>72</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t entries_per_bucket</h3>
<p>Number of entries in a bucket.</p>
<p>Definition at line <b>73</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t used_entries</h3>
<p>How many entries are used.</p>
<p>Definition at line <b>74</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t bucket_mask</h3>
<p>To find which bucket the key is in.</p>
<p>Definition at line <b>75</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t bucket_shift</h3>
<p>Convert bucket to table offset.</p>
<p>Definition at line <b>76</b> of file <b>rte_fbk_hash.h</b>.</p> <h3><b>rte_fbk_hash_fn</b> hash_func</h3>
<p>The hash function.</p>
<p>Definition at line <b>77</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t init_val</h3>
<p>For initialising hash function.</p>
<p>Definition at line <b>78</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>union <b>rte_fbk_hash_entry</b> t[]</h3>
<p>A flat table of all buckets.</p>
<p>Definition at line <b>81</b> of file <b>rte_fbk_hash.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
