---
title: "rte_tel_data_add_array_container(3)"
name: "rte_tel_data_add_array_container"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tel_data_add_array_container/"
description: "rte_telemetry.h"
---

<p>rte_telemetry.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_TEL_MAX_STRING_LEN 128
#define RTE_TEL_MAX_SINGLE_STRING_LEN 8192
#define RTE_TEL_MAX_DICT_ENTRIES 256
#define RTE_TEL_MAX_ARRAY_ENTRIES 512</code></pre><h3>Typedefs</h3><pre><code>typedef int(* telemetry_cb) (const char *cmd, const char *params, struct rte_tel_data *info)
typedef int(* telemetry_arg_cb) (const char *cmd, const char *params, void *arg, struct rte_tel_data *info)</code></pre><h3>Enumerations</h3><p>enum rte_tel_value_type { }</p><h3>Functions</h3><p>int rte_tel_data_start_array (struct rte_tel_data *d, enum rte_tel_value_type type) int rte_tel_data_start_dict (struct rte_tel_data *d) int rte_tel_data_string (struct rte_tel_data *d, const char *str) int rte_tel_data_add_array_string (struct rte_tel_data *d, const char *str) int rte_tel_data_add_array_int (struct rte_tel_data *d, int64_t x) int rte_tel_data_add_array_uint (struct rte_tel_data *d, uint64_t x) int rte_tel_data_add_array_container (struct rte_tel_data *d, struct rte_tel_data *val, int keep) __rte_experimental int rte_tel_data_add_array_uint_hex (struct rte_tel_data *d, uint64_t val, uint8_t display_bitwidth) int rte_tel_data_add_dict_string (struct rte_tel_data *d, const char *name, const char *val) int rte_tel_data_add_dict_int (struct rte_tel_data *d, const char *name, int64_t val) int rte_tel_data_add_dict_uint (struct rte_tel_data *d, const char *name, uint64_t val) int rte_tel_data_add_dict_container (struct rte_tel_data *d, const char *name, struct rte_tel_data *val, int keep) __rte_experimental int rte_tel_data_add_dict_uint_hex (struct rte_tel_data *d, const char *name, uint64_t val, uint8_t display_bitwidth) int rte_telemetry_register_cmd (const char *cmd, telemetry_cb fn, const char *help) __rte_experimental int rte_telemetry_register_cmd_arg (const char *cmd, telemetry_arg_cb fn, void *arg, const char *help) struct rte_tel_data * rte_tel_data_alloc (void) __rte_malloc __rte_dealloc(rte_tel_data_free</p><h2>Detailed Description</h2>
<p>RTE Telemetry.</p>

<p>The telemetry library provides a method to retrieve statistics from DPDK by sending a request message over a socket. DPDK will send a JSON encoded response containing telemetry data.</p>
<p>Definition in file <b>rte_telemetry.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TEL_MAX_STRING_LEN 128</h3>
<p>Maximum length for string used in object.</p>
<p>Definition at line <b>17</b> of file <b>rte_telemetry.h</b>.</p> <h3>#define RTE_TEL_MAX_SINGLE_STRING_LEN 8192</h3>
<p>Maximum length of string.</p>
<p>Definition at line <b>19</b> of file <b>rte_telemetry.h</b>.</p> <h3>#define RTE_TEL_MAX_DICT_ENTRIES 256</h3>
<p>Maximum number of dictionary entries.</p>
<p>Definition at line <b>21</b> of file <b>rte_telemetry.h</b>.</p> <h3>#define RTE_TEL_MAX_ARRAY_ENTRIES 512</h3>
<p>Maximum number of array entries.</p>
<p>Definition at line <b>23</b> of file <b>rte_telemetry.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* telemetry_cb) (const char *cmd, const char *params, struct rte_tel_data *info)</h3>
<p>This telemetry callback is used when registering a telemetry command. It handles getting and formatting information to be returned to telemetry when requested.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> The cmd that was requested by the client.
<br/>
<i>params</i> Contains data required by the callback function.
<br/>
<i>info</i> The information to be returned to the caller.</p>
<p><b>Returns</b></p>
<p>Length of buffer used on success.</p>
<p>Negative integer on error.</p> <p>Definition at line <b>301</b> of file <b>rte_telemetry.h</b>.</p> <h3><b>typedef</b> int(* telemetry_arg_cb) (const char *cmd, const char *params, void *arg, struct rte_tel_data *info)</h3>
<p>This telemetry callback is used when registering a telemetry command with <b>rte_telemetry_register_cmd_arg()</b>.</p>

<p>It handles getting and formatting information to be returned to telemetry when requested.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> The cmd that was requested by the client.
<br/>
<i>params</i> Contains data required by the callback function.
<br/>
<i>arg</i> The opaque value that was passed to <b>rte_telemetry_register_cmd_arg()</b>.
<br/>
<i>info</i> The information to be returned to the caller.</p>
<p><b>Returns</b></p>
<p>Length of buffer used on success.</p>
<p>Negative integer on error.</p> <p>Definition at line <b>325</b> of file <b>rte_telemetry.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_tel_value_type</b></h3>
<p>The types of data that can be managed in arrays or dicts. For arrays, this must be specified at creation time, while for dicts this is specified implicitly each time an element is added via calling a type-specific function.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TEL_INT_VAL </i></b></dt> 
<dd>a string value</dd> 
<dt><b><i>RTE_TEL_UINT_VAL </i></b></dt> 
<dd>a signed 64-bit int value</dd> 
<dt><b><i>RTE_TEL_CONTAINER </i></b></dt> 
<dd>an unsigned 64-bit int value</dd>
</dl>
<p>Definition at line <b>44</b> of file <b>rte_telemetry.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_tel_data_start_array (struct rte_tel_data * d, enum <b>rte_tel_value_type</b> type)</h3>
<p>Start an array of the specified type for returning from a callback</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>type</i> The type of the array of data</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error</p> <h3>int rte_tel_data_start_dict (struct rte_tel_data * d)</h3>
<p>Start a dictionary of values for returning from a callback</p>

<p>Dictionaries consist of key-values pairs to be returned, where the keys, or names, are strings and the values can be any of the types supported by telemetry. Name strings may only contain alphanumeric characters as well as '_' or '/'</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error</p> <h3>int rte_tel_data_string (struct rte_tel_data * d, const char * str)</h3>
<p>Set a string for returning from a callback</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>str</i> The string to be returned in the data structure</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error, E2BIG on string truncation</p> <h3>int rte_tel_data_add_array_string (struct rte_tel_data * d, const char * str)</h3>
<p>Add a string to an array. The array must have been started by <b>rte_tel_data_start_array()</b> with RTE_TEL_STRING_VAL as the type parameter.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>str</i> The string to be returned in the array</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error, E2BIG on string truncation</p> <h3>int rte_tel_data_add_array_int (struct rte_tel_data * d, int64_t x)</h3>
<p>Add an int to an array. The array must have been started by <b>rte_tel_data_start_array()</b> with RTE_TEL_INT_VAL as the type parameter.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>x</i> The number to be returned in the array</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error</p> <h3>int rte_tel_data_add_array_uint (struct rte_tel_data * d, uint64_t x)</h3>
<p>Add an unsigned value to an array. The array must have been started by <b>rte_tel_data_start_array()</b> with RTE_TEL_UINT_VAL as the type parameter.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>x</i> The number to be returned in the array</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error</p> <h3>int rte_tel_data_add_array_container (struct rte_tel_data * d, struct rte_tel_data * val, int keep)</h3>
<p>Add a container to an array. A container is an existing telemetry data array. The array the container is to be added to must have been started by <b>rte_tel_data_start_array()</b> with RTE_TEL_CONTAINER as the type parameter. The container type must be an array of type uint64_t/int/string.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>val</i> The pointer to the container to be stored in the array.
<br/>
<i>keep</i> Flag to indicate that the container memory should not be automatically freed by the telemetry library once it has finished with the data. 1 = keep, 0 = free.</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error</p> <h3>__rte_experimental int rte_tel_data_add_array_uint_hex (struct rte_tel_data * d, uint64_t val, uint8_t display_bitwidth)</h3>
<p>Convert an unsigned integer to hexadecimal encoded strings and add this string to an array. The array must have been started by <b>rte_tel_data_start_array()</b> with RTE_TEL_STRING_VAL as the type parameter.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback.
<br/>
<i>val</i> The number to be returned in the array as a hexadecimal encoded strings.
<br/>
<i>display_bitwidth</i> The display bit width of the 'val'. If 'display_bitwidth' is zero, the value is stored in the array as no-padding zero hexadecimal encoded string, or the value is stored as padding zero to specified hexadecimal width.</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error.</p> <h3>int rte_tel_data_add_dict_string (struct rte_tel_data * d, const char * name, const char * val)</h3>
<p>Add a string value to a dictionary. The dict must have been started by <b>rte_tel_data_start_dict()</b>.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>name</i> The name the value is to be stored under in the dict Must contain only alphanumeric characters or the symbols: '_' or '/'
<br/>
<i>val</i> The string to be stored in the dict</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error, E2BIG on string truncation of either name or value.</p> <h3>int rte_tel_data_add_dict_int (struct rte_tel_data * d, const char * name, int64_t val)</h3>
<p>Add an int value to a dictionary. The dict must have been started by <b>rte_tel_data_start_dict()</b>.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>name</i> The name the value is to be stored under in the dict Must contain only alphanumeric characters or the symbols: '_' or '/'
<br/>
<i>val</i> The number to be stored in the dict</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error, E2BIG on string truncation of name.</p> <h3>int rte_tel_data_add_dict_uint (struct rte_tel_data * d, const char * name, uint64_t val)</h3>
<p>Add an unsigned value to a dictionary. The dict must have been started by <b>rte_tel_data_start_dict()</b>.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>name</i> The name the value is to be stored under in the dict Must contain only alphanumeric characters or the symbols: '_' or '/'
<br/>
<i>val</i> The number to be stored in the dict</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error, E2BIG on string truncation of name.</p> <h3>int rte_tel_data_add_dict_container (struct rte_tel_data * d, const char * name, struct rte_tel_data * val, int keep)</h3>
<p>Add a container to a dictionary. A container is an existing telemetry data array. The dict the container is to be added to must have been started by <b>rte_tel_data_start_dict()</b>. The container must be an array of type uint64_t/int/string.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback
<br/>
<i>name</i> The name the value is to be stored under in the dict. Must contain only alphanumeric characters or the symbols: '_' or '/'
<br/>
<i>val</i> The pointer to the container to be stored in the dict.
<br/>
<i>keep</i> Flag to indicate that the container memory should not be automatically freed by the telemetry library once it has finished with the data. 1 = keep, 0 = free.</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error</p> <h3>__rte_experimental int rte_tel_data_add_dict_uint_hex (struct rte_tel_data * d, const char * name, uint64_t val, uint8_t display_bitwidth)</h3>
<p>Convert an unsigned integer to hexadecimal encoded strings and add this string to an dictionary. The dict must have been started by <b>rte_tel_data_start_dict()</b>.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The data structure passed to the callback.
<br/>
<i>name</i> The name of the value is to be stored in the dict. Must contain only alphanumeric characters or the symbols: '_' or '/'.
<br/>
<i>val</i> The number to be stored in the dict as a hexadecimal encoded strings.
<br/>
<i>display_bitwidth</i> The display bit width of the 'val'. If 'display_bitwidth' is zero, the value is stored in the array as no-padding zero hexadecimal encoded string, or the value is stored as padding zero to specified hexadecimal width.</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on error.</p> <h3>int rte_telemetry_register_cmd (const char * cmd, <b>telemetry_cb</b> fn, const char * help)</h3>
<p>Used when registering a command and callback function with telemetry.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> The command to register with telemetry.
<br/>
<i>fn</i> Callback function to be called when the command is requested.
<br/>
<i>help</i> Help text for the command.</p>
<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-EINVAL for invalid parameters failure.</p>

<p>-ENOMEM for mem allocation failure.</p> <h3>__rte_experimental int rte_telemetry_register_cmd_arg (const char * cmd, <b>telemetry_arg_cb</b> fn, void * arg, const char * help)</h3>
<p>Used when registering a command and callback function with telemetry.</p>

<p><b>Parameters</b></p>
<p><i>cmd</i> The command to register with telemetry.
<br/>
<i>fn</i> Callback function to be called when the command is requested.
<br/>
<i>arg</i> An opaque value that will be passed to the callback function.
<br/>
<i>help</i> Help text for the command.</p>
<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-EINVAL for invalid parameters failure.</p>

<p>-ENOMEM for mem allocation failure.</p> <h3>struct rte_tel_data * rte_tel_data_alloc (void )</h3>
<p>Get a pointer to a container with memory allocated. The container is to be used embedded within an existing telemetry dict/array.</p>

<p><b>Returns</b></p>
<p>Pointer to a container.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
