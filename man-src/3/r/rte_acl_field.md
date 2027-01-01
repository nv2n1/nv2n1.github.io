---
title: "rte_acl_field(3)"
name: "rte_acl_field"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_acl_field/"
description: "rte_acl_field"
---

<p>rte_acl_field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_acl.h&gt;</code></pre><h3>Data Fields</h3><p>union rte_acl_field_types value union rte_acl_field_types mask_range</p><h2>Detailed Description</h2>
<p>Defines the value of a field for a rule.</p>
<p>Definition at line <b>76</b> of file <b>rte_acl.h</b>.</p> <h2>Field Documentation</h2> <h3>union rte_acl_field_types value</h3>
<p>a 1,2,4, or 8 byte value of the field.</p>
<p>Definition at line <b>77</b> of file <b>rte_acl.h</b>.</p> <h3>union rte_acl_field_types mask_range</h3>
<p>depending on field type: mask -&gt; 1.2.3.4/32 value=0x1020304, mask_range=32, range -&gt; 0 : 65535 value=0, mask_range=65535, bitmask -&gt; 0x06/0xff value=6, mask_range=0xff.</p>
<p>Definition at line <b>79</b> of file <b>rte_acl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
