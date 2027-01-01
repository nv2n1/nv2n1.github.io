---
title: "rte_acl_field_def(3)"
name: "rte_acl_field_def"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_acl_field_def/"
description: "rte_acl_field_def"
---

<p>rte_acl_field_def</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_acl.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t type uint8_t size uint8_t field_index uint8_t input_index uint32_t offset</p><h2>Detailed Description</h2>
<p>ACL Field definition. Each field in the ACL rule has an associate definition. It defines the type of field, its size, its offset in the input buffer, the field index, and the input index. For performance reasons, the inner loop of the search function is unrolled to process four input bytes at a time. This requires the input to be grouped into sets of 4 consecutive bytes. The loop processes the first input byte as part of the setup and then subsequent bytes must be in groups of 4 consecutive bytes.</p>
<p>Definition at line <b>52</b> of file <b>rte_acl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>type - RTE_ACL_FIELD_TYPE_*.</p>
<p>Definition at line <b>53</b> of file <b>rte_acl.h</b>.</p> <h3>uint8_t size</h3>
<p>size of field 1,2,4, or 8.</p>
<p>Definition at line <b>54</b> of file <b>rte_acl.h</b>.</p> <h3>uint8_t field_index</h3>
<p>index of field inside the rule.</p>
<p>Definition at line <b>55</b> of file <b>rte_acl.h</b>.</p> <h3>uint8_t input_index</h3>
<p>0-N input index.</p>
<p>Definition at line <b>56</b> of file <b>rte_acl.h</b>.</p> <h3>uint32_t offset</h3>
<p>offset to start of field.</p>
<p>Definition at line <b>57</b> of file <b>rte_acl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
