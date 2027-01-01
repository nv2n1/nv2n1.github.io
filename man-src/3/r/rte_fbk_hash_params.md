---
title: "rte_fbk_hash_params(3)"
name: "rte_fbk_hash_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fbk_hash_params/"
description: "rte_fbk_hash_params"
---

<p>rte_fbk_hash_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_fbk_hash.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t entries uint32_t entries_per_bucket int socket_id rte_fbk_hash_fn hash_func uint32_t init_val</p><h2>Detailed Description</h2>
<p>Parameters used when creating four-byte key hash table.</p>
<p>Definition at line <b>49</b> of file <b>rte_fbk_hash.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Name of the hash table.</p>
<p>Definition at line <b>50</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t entries</h3>
<p>Total number of entries.</p>
<p>Definition at line <b>51</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t entries_per_bucket</h3>
<p>Number of entries in a bucket.</p>
<p>Definition at line <b>52</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>int socket_id</h3>
<p>Socket to allocate memory on.</p>
<p>Definition at line <b>53</b> of file <b>rte_fbk_hash.h</b>.</p> <h3><b>rte_fbk_hash_fn</b> hash_func</h3>
<p>The hash function.</p>
<p>Definition at line <b>54</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t init_val</h3>
<p>For initialising hash function.</p>
<p>Definition at line <b>55</b> of file <b>rte_fbk_hash.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
