---
title: "rte_argparse_arg(3)"
name: "rte_argparse_arg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_argparse_arg/"
description: "rte_argparse_arg"
---

<p>rte_argparse_arg</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_argparse.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name_long const char * name_short const char * help void * val_saver void * val_set enum rte_argparse_value_required value_required enum rte_argparse_value_type value_type uint32_t flags</p><h2>Detailed Description</h2>
<p>A structure used to hold argument's configuration.</p>
<p>Definition at line <b>85</b> of file <b>rte_argparse.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name_long</h3>
<p>Long name of the argument: 1) If the argument is optional, it must start with --. 2) If the argument is positional, it must not start with -. 3) Other case will be considered as error.</p>
<p>Definition at line <b>92</b> of file <b>rte_argparse.h</b>.</p> <h3>const char* name_short</h3>
<p>Short name of the argument: 1) This field could be set only when name_long is optional, and must start with a hyphen (-) followed by an English letter. 2) Other case it should be set NULL.</p>
<p>Definition at line <b>99</b> of file <b>rte_argparse.h</b>.</p> <h3>const char* help</h3>
<p>Help information of the argument, must not be NULL.</p>
<p>Definition at line <b>102</b> of file <b>rte_argparse.h</b>.</p> <h3>void* val_saver</h3>
<p>Saver for the argument's value. 1) If this field is NULL, the callback is used for parsing argument. 2) If this field is not NULL, the argument's value will be automatically saved.</p>
<p>Definition at line <b>109</b> of file <b>rte_argparse.h</b>.</p> <h3>void* val_set</h3>
<p>If val_saver is NULL, this filed (cast as (uint32_t)val_set) will be used as the first parameter to invoke callback.</p>

<p>If val_saver is not NULL, then: 1) If argument has no value, *val_saver will be set to val_set. 2) If argument has optional value but doesn't take value this time, *val_saver will be set to val_set. 3) Other case it should be set NULL.</p>
<p>Definition at line <b>120</b> of file <b>rte_argparse.h</b>.</p> <h3>enum <b>rte_argparse_value_required</b> value_required</h3>
<p>Specify if the argument takes a value,</p>
<p><b>See also</b></p>
<p>enum <b>rte_argparse_value_required</b>.</p>
<p>Definition at line <b>123</b> of file <b>rte_argparse.h</b>.</p> <h3>enum <b>rte_argparse_value_type</b> value_type</h3>
<p>The type of the argument,</p>
<p><b>See also</b></p>
<p>enum <b>rte_argparse_value_type</b>.</p>
<p>Definition at line <b>125</b> of file <b>rte_argparse.h</b>.</p> <h3>uint32_t flags</h3>
<p>any additional flags for this argument</p>
<p>Definition at line <b>128</b> of file <b>rte_argparse.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
