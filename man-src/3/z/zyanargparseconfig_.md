---
title: "ZyanArgParseConfig_(3)"
name: "zyanargparseconfig_"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zyanargparseconfig_/"
description: "ZyanArgParseConfig_"
---

<p>ZyanArgParseConfig_</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ArgParse.h&gt;</code></pre><h3>Public Attributes</h3><p>const char ** argv ZyanUSize argc ZyanUSize min_unnamed_args ZyanUSize max_unnamed_args ZyanArgParseDefinition * args</p><h2>Detailed Description</h2>
<p>Configuration for argument parsing.</p> <h2>Member Data Documentation</h2> <h3>ZyanUSize ZyanArgParseConfig_::argc</h3>
<p><b>argc</b><b> argument passed to </b>main<b> by LibC.</b></p> <h3><b>ZyanArgParseDefinition</b>* ZyanArgParseConfig_::args</h3>
<p>Argument definition array, or ZYAN_NULL.</p>

<p>Expects a pointer to an array of <b>ZyanArgParseDefinition</b><b> instances. The array is terminated by setting the </b>.name<b> field of the last element to </b>ZYAN_NULL<b>. If no named arguments should be parsed, you can also set this to </b>ZYAN_NULL<b>.</b></p> <h3>const char** ZyanArgParseConfig_::argv</h3>
<p><b>argv</b><b> argument passed to </b>main<b> by LibC.</b></p> <h3>ZyanUSize ZyanArgParseConfig_::max_unnamed_args</h3>
<p>Maximum # of accepted unnamed / anonymous arguments.</p> <h3>ZyanUSize ZyanArgParseConfig_::min_unnamed_args</h3>
<p>Minimum # of accepted unnamed / anonymous arguments.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
