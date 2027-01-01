---
title: "rte_flow_item(3)"
name: "rte_flow_item"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item/"
description: "rte_flow_item"
---

<p>rte_flow_item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_flow_item_type type const void * spec const void * last const void * mask</p><h2>Detailed Description</h2>
<p>Matching pattern item definition.</p>

<p>A pattern is formed by stacking items starting from the lowest protocol layer to match. This stacking restriction does not apply to meta items which can be placed anywhere in the stack without affecting the meaning of the resulting pattern.</p>

<p>Patterns are terminated by END items.</p>

<p>The spec field should be a valid pointer to a structure of the related item type. It may remain unspecified (NULL) in many cases to request broad (nonspecific) matching. In such cases, last and mask must also be set to NULL.</p>

<p>Optionally, last can point to a structure of the same type to define an inclusive range. This is mostly supported by integer and address fields, may cause errors otherwise. Fields that do not support ranges must be set to 0 or to the same value as the corresponding fields in spec.</p>

<p>Only the fields defined to nonzero values in the default masks (see rte_flow_item_{name}_mask constants) are considered relevant by default. This can be overridden by providing a mask structure of the same type with applicable bits set to one. It can also be used to partially filter out specific fields (e.g. as an alternate mean to match ranges of IP addresses).</p>

<p>Mask is a simple bit-mask applied before interpreting the contents of spec and last, which may yield unexpected results if not used carefully. For example, if for an IPv4 address field, spec provides 10.1.2.3, last provides 10.3.4.5 and mask provides 255.255.0.0, the effective range becomes 10.1.0.0 to 10.3.255.255.</p>
<p>Definition at line <b>2127</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_flow_item_type</b> type</h3>
<p>Item type.</p>
<p>Definition at line <b>2128</b> of file <b>rte_flow.h</b>.</p> <h3>const void* spec</h3>
<p>Pointer to item specification structure.</p>
<p>Definition at line <b>2129</b> of file <b>rte_flow.h</b>.</p> <h3>const void* last</h3>
<p>Defines an inclusive range (spec to last).</p>
<p>Definition at line <b>2130</b> of file <b>rte_flow.h</b>.</p> <h3>const void* mask</h3>
<p>Bit-mask applied to spec and last.</p>
<p>Definition at line <b>2131</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
