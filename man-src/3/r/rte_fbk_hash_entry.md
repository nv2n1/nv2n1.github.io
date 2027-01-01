---
title: "rte_fbk_hash_entry(3)"
name: "rte_fbk_hash_entry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fbk_hash_entry/"
description: "rte_fbk_hash_entry"
---

<p>rte_fbk_hash_entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_fbk_hash.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t whole_entry struct { uint16_t is_entry uint16_t value uint32_t key } entry</p><h2>Detailed Description</h2>
<p>Individual entry in the four-byte key hash table.</p>
<p>Definition at line <b>59</b> of file <b>rte_fbk_hash.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t whole_entry</h3>
<p>For accessing entire entry.</p>
<p>Definition at line <b>60</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint16_t is_entry</h3>
<p>Non-zero if entry is active.</p>
<p>Definition at line <b>62</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint16_t value</h3>
<p>Value returned by lookup.</p>
<p>Definition at line <b>63</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>uint32_t key</h3>
<p>Key used to find value.</p>
<p>Definition at line <b>64</b> of file <b>rte_fbk_hash.h</b>.</p> <h3>struct { ... } entry</h3>
<p>For accessing each entry part.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
