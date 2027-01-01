---
title: "RTE_ARGPARSE_VALUE_TYPE_CORELIST(3)"
name: "rte_argparse_value_type_corelist"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_argparse_value_type_corelist/"
description: "rte_argparse.h"
---

<p>rte_argparse.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_argparse_arg struct rte_argparse</p><h3>Typedefs</h3><pre><code>typedef int(* rte_arg_parser_t) (uint32_t index, const char *value, void *opaque)</code></pre><h3>Enumerations</h3><p>enum rte_argparse_value_required { RTE_ARGPARSE_VALUE_NONE, RTE_ARGPARSE_VALUE_REQUIRED, RTE_ARGPARSE_VALUE_OPTIONAL } enum rte_argparse_value_type { RTE_ARGPARSE_VALUE_TYPE_NONE = 0, RTE_ARGPARSE_VALUE_TYPE_INT, RTE_ARGPARSE_VALUE_TYPE_U8, RTE_ARGPARSE_VALUE_TYPE_U16, RTE_ARGPARSE_VALUE_TYPE_U32, RTE_ARGPARSE_VALUE_TYPE_U64, RTE_ARGPARSE_VALUE_TYPE_STR, RTE_ARGPARSE_VALUE_TYPE_BOOL, RTE_ARGPARSE_VALUE_TYPE_CORELIST } enum rte_argparse_arg_flags { RTE_ARGPARSE_FLAG_SUPPORT_MULTI = RTE_BIT32(0) }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_argparse_parse (const struct rte_argparse *obj, int argc, char **argv)
__rte_experimental void rte_argparse_print_help (FILE *stream, const struct rte_argparse *obj)
__rte_experimental int rte_argparse_parse_type (const char *str, enum rte_argparse_value_type val_type, void *val)</code></pre><h2>Detailed Description</h2>
<p>Argument parsing API.</p>

<p>The argument parsing API makes it easy to write user-friendly command-line program. The program defines what arguments it requires, and the API will parse those arguments from [argc, argv].</p>

<p>The API provides the following functions: 1) Support parsing optional argument (which could take with no-value, required-value and optional-value. 2) Support parsing positional argument (which must take with required-value). 3) Support automatic generate usage information. 4) Support issue errors when provided with invalid arguments.</p>

<p>There are two ways to parse arguments: 1) AutoSave: for which known value types, the way can be used. 2) Callback: will invoke user callback to parse.</p>
<p>Definition in file <b>rte_argparse.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_arg_parser_t) (uint32_t index, const char *value, void *opaque)</h3>
<p>Callback prototype used by parsing specified arguments.</p>

<p><b>Parameters</b></p>
<p><i>index</i> The argument's index, coming from argument's val_set field.
<br/>
<i>value</i> The value corresponding to the argument, it may be NULL (e.g. the argument has no value, or the argument has optional value but doesn't provided value).
<br/>
<i>opaque</i> An opaque pointer coming from the caller.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p>
<p>Definition at line <b>145</b> of file <b>rte_argparse.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_argparse_value_required</b></h3>
<p>enum defining whether an argument takes a value or not.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ARGPARSE_VALUE_NONE </i></b></dt> 
<dd>The argument takes no value.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_REQUIRED </i></b></dt> 
<dd>The argument must have a value.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_OPTIONAL </i></b></dt> 
<dd>The argument has optional value.</dd>
</dl>
<p>Definition at line <b>43</b> of file <b>rte_argparse.h</b>.</p> <h3>enum <b>rte_argparse_value_type</b></h3>
<p>enum defining the type of the argument, integer, boolean or just string</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_NONE </i></b></dt> 
<dd>Argument takes no value, or value type not specified. Should be used when argument is to be handled via callback.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_INT </i></b></dt> 
<dd>The argument's value is int type.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_U8 </i></b></dt> 
<dd>The argument's value is uint8 type.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_U16 </i></b></dt> 
<dd>The argument's value is uint16 type.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_U32 </i></b></dt> 
<dd>The argument's value is uint32 type.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_U64 </i></b></dt> 
<dd>The argument's value is uint64 type.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_STR </i></b></dt> 
<dd>The argument's value is string type.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_BOOL </i></b></dt> 
<dd>The argument's value is boolean flag type.</dd> 
<dt><b><i>RTE_ARGPARSE_VALUE_TYPE_CORELIST </i></b></dt> 
<dd>The argument's value is a corelist.</dd>
</dl>
<p>Definition at line <b>53</b> of file <b>rte_argparse.h</b>.</p> <h3>enum <b>rte_argparse_arg_flags</b></h3>
<p>Additional flags which may be specified for each argument</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ARGPARSE_FLAG_SUPPORT_MULTI </i></b></dt> 
<dd>argument may be specified multiple times on the commandline</dd>
</dl>
<p>Definition at line <b>77</b> of file <b>rte_argparse.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_argparse_parse (const struct <b>rte_argparse</b> * obj, int argc, char ** argv)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Parse parameters passed until all are processed, or until a &quot;--&quot; parameter is encountered.</p>

<p><b>Parameters</b></p>
<p><i>obj</i> Parser object.
<br/>
<i>argc</i> Parameters count.
<br/>
<i>argv</i> Array of parameters points.</p>
<p><b>Returns</b></p>
<p>number of arguments parsed (&gt;= 0) on success. Otherwise negative error code is returned.</p> <h3>__rte_experimental void rte_argparse_print_help (FILE * stream, const struct <b>rte_argparse</b> * obj)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Output the help text information for the given argparse object.</p>

<p><b>Parameters</b></p>
<p><i>stream</i> Output file handle, e.g. stdout, stderr, on which to print the help text.
<br/>
<i>obj</i> Parser object.</p> <h3>__rte_experimental int rte_argparse_parse_type (const char * str, enum <b>rte_argparse_value_type</b> val_type, void * val)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Parse the value from the input string based on the value type.</p>

<p><b>Parameters</b></p>
<p><i>str</i> Input string.
<br/>
<i>val_type</i> The value type,</p>
<p><b>See also</b></p>
<p><b>rte_argparse_value_type</b>.</p>
<p><b>Parameters</b></p>
<p><i>val</i> Saver for the value.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
