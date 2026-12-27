---
title: "brlapi_param_properties_t(3)"
name: "brlapi_param_properties_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_param_properties_t/"
description: "brlapi_param_properties_t"
---

<p>brlapi_param_properties_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;brlapi_param.h&gt;</code></pre><h3>Data Fields</h3><p>brlapi_param_type_t type uint16_t arraySize uint16_t isArray:1 uint16_t canRead:1 uint16_t canWrite:1 uint16_t canWatch:1 uint16_t abiPadding1:4 uint16_t hasSubparam:1</p><h2>Detailed Description</h2>
<p>Structure that describes the properties of a parameter</p> <h2>Field Documentation</h2> <h3>uint16_t brlapi_param_properties_t::abiPadding1</h3> <h3>uint16_t brlapi_param_properties_t::arraySize</h3>
<p>If .isArray is true, the number of elements in the parameter's value; if .isArray is false then the number of elements in the parameter's value is always exactly one</p> <h3>uint16_t brlapi_param_properties_t::canRead</h3>
<p>True if the parameter is readable</p> <h3>uint16_t brlapi_param_properties_t::canWatch</h3>
<p>True if the parameter can be watched</p> <h3>uint16_t brlapi_param_properties_t::canWrite</h3>
<p>True if the parameter is writable</p> <h3>uint16_t brlapi_param_properties_t::hasSubparam</h3>
<p>whether the Parameter uses the subparam argument</p> <h3>uint16_t brlapi_param_properties_t::isArray</h3>
<p>True if the parameter's value contains several values; &lt; False means always axactly one</p> <h3><b>brlapi_param_type_t</b> brlapi_param_properties_t::type</h3>
<p>Type of the parameter's value</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
