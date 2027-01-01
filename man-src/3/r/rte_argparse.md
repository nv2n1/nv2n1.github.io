---
title: "rte_argparse(3)"
name: "rte_argparse"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_argparse/"
description: "rte_argparse"
---

<p>rte_argparse</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_argparse.h&gt;</code></pre><h3>Data Fields</h3><p>const char * prog_name const char * usage const char * descriptor const char * epilog bool exit_on_error bool ignore_non_flag_args rte_arg_parser_t callback void * opaque void(* print_help )(const struct rte_argparse *obj) void * reserved [15] struct rte_argparse_arg args []</p><h2>Detailed Description</h2>
<p>A structure used to hold argparse's configuration.</p>
<p>Definition at line <b>150</b> of file <b>rte_argparse.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* prog_name</h3>
<p>Program name. Must not be NULL.</p>
<p>Definition at line <b>152</b> of file <b>rte_argparse.h</b>.</p> <h3>const char* usage</h3>
<p>How to use the program. Must not be NULL.</p>
<p>Definition at line <b>154</b> of file <b>rte_argparse.h</b>.</p> <h3>const char* descriptor</h3>
<p>Explain what the program does. Could be NULL.</p>
<p>Definition at line <b>156</b> of file <b>rte_argparse.h</b>.</p> <h3>const char* epilog</h3>
<p>Text at the bottom of help. Could be NULL.</p>
<p>Definition at line <b>158</b> of file <b>rte_argparse.h</b>.</p> <h3>bool exit_on_error</h3>
<p>Whether exit when error.</p>
<p>Definition at line <b>160</b> of file <b>rte_argparse.h</b>.</p> <h3>bool ignore_non_flag_args</h3>
<p>behave like getopt and move non-flag args to the end, ignoring them otherwise. If this flag is specified, no positional args are allowed.</p>
<p>Definition at line <b>164</b> of file <b>rte_argparse.h</b>.</p> <h3><b>rte_arg_parser_t</b> callback</h3>
<p>User callback for parsing arguments.</p>
<p>Definition at line <b>168</b> of file <b>rte_argparse.h</b>.</p> <h3>void* opaque</h3>
<p>Opaque which used to invoke callback.</p>
<p>Definition at line <b>170</b> of file <b>rte_argparse.h</b>.</p> <h3>void(* print_help) (const struct <b>rte_argparse</b> *obj)</h3>
<p>Function pointer for printing usage when -h is passed. If this is NULL, default printing function will be used.</p>
<p>Definition at line <b>175</b> of file <b>rte_argparse.h</b>.</p> <h3>void* reserved[15]</h3>
<p>Reserved field used for future extension.</p>
<p>Definition at line <b>177</b> of file <b>rte_argparse.h</b>.</p> <h3>struct <b>rte_argparse_arg</b> args[]</h3>
<p>Arguments configuration. Must ended with ARGPARSE_ARG_END().</p>
<p>Definition at line <b>179</b> of file <b>rte_argparse.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
