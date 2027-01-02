---
title: "r_util(3)"
name: "r_util"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_util/"
description: "r_util – radare2 utility library"
---

<p><code>r_util</code> – radare2 utility library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_util.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_util</code> library provides a comprehensive collection of utility functions for radare2, including number parsing, string manipulation, buffer management, memory operations, file handling, and various data structures. It serves as the foundation for many other radare2 libraries.</p> <h2>NUMBERS</h2>
<p>Parse and format numeric values, convert textual representations into integers, recognize human-friendly unit suffixes, and evaluate simple mathematical expressions. Useful for configuration parsing, user input handling and preparing numbers for display.</p>
<p><var>RNum *</var> <code>r_num_new</code>(<var>RNumCallback cb</var>, <var>RNumCallback2 cb2</var>, <var>void *ptr</var>)</p>
<p>Creates a new number parsing context with custom callbacks.</p>
<p><var>ut64</var> <code>r_num_get</code>(<var>RNum *num</var>, <var>const char *str</var>)</p>
<p>Parses a string into a 64-bit unsigned integer, supporting various formats.</p>
<p><var>ut64</var> <code>r_num_math</code>(<var>RNum *num</var>, <var>const char *str</var>)</p>
<p>Evaluates mathematical expressions in strings.</p>
<p><var>char *</var> <code>r_num_units</code>(<var>char *buf</var>, <var>size_t len</var>, <var>ut64 number</var>)</p>
<p>Formats a number with appropriate units (KB, MB, etc.).</p> <h2>BUFFERS</h2>
<p>Create and manipulate in-memory buffers that support reading, writing, seeking and size queries — handy for temporary storage, streaming data between components, or abstracting underlying storage.</p>
<p><var>RBuffer *</var> <code>r_buf_new</code>(<var>void</var>)</p>
<p>Creates a new buffer.</p>
<p><var>st64</var> <code>r_buf_read</code>(<var>RBuffer *b</var>, <var>ut8 *buf</var>, <var>ut64 len</var>)</p>
<p>Reads data from a buffer.</p>
<p><var>st64</var> <code>r_buf_write</code>(<var>RBuffer *b</var>, <var>const ut8 *buf</var>, <var>ut64 len</var>)</p>
<p>Writes data to a buffer.</p>
<p><var>st64</var> <code>r_buf_seek</code>(<var>RBuffer *b</var>, <var>st64 addr</var>, <var>int whence</var>)</p>
<p>Seeks to a position in the buffer.</p>
<p><var>ut64</var> <code>r_buf_size</code>(<var>RBuffer *b</var>)</p>
<p>Returns the size of the buffer.</p> <h2>STRINGS</h2>
<p>Common string helpers for allocation, concatenation, searching, replacement and splitting. They make safe text manipulation and higher-level processing simpler and less error-prone.</p>
<p><var>char *</var> <code>r_str_new</code>(<var>const char *str</var>)</p>
<p>Creates a new string (duplicate).</p>
<p><var>char *</var> <code>r_str_append</code>(<var>char *str</var>, <var>const char *new</var>)</p>
<p>Appends a string to another.</p>
<p><var>bool</var> <code>r_str_startswith</code>(<var>const char *str</var>, <var>const char *needle</var>)</p>
<p>Checks if a string starts with a prefix.</p>
<p><var>char *</var> <code>r_str_replace</code>(<var>char *str</var>, <var>const char *find</var>, <var>const char *replace</var>, <var>int *count</var>)</p>
<p>Replaces substrings in a string.</p>
<p><var>RList *</var> <code>r_str_split_list</code>(<var>char *str</var>, <var>const char *c</var>, <var>int n</var>)</p>
<p>Splits a string into a list.</p> <h2>LISTS</h2>
<p>Lightweight linked-list utilities for creating, appending, indexing and querying lists of pointers. Use these when a simple ordered collection is sufficient.</p>
<p><var>RList *</var> <code>r_list_new</code>(<var>void</var>)</p>
<p>Creates a new linked list.</p>
<p><var>void</var> <code>r_list_append</code>(<var>RList *list</var>, <var>void *data</var>)</p>
<p>Appends data to a list.</p>
<p><var>void *</var> <code>r_list_get_n</code>(<var>RList *list</var>, <var>int n</var>)</p>
<p>Gets the nth element from a list.</p>
<p><var>int</var> <code>r_list_length</code>(<var>RList *list</var>)</p>
<p>Returns the length of a list.</p> <h2>MEMORY</h2>
<p>Convenience wrappers for allocating, duplicating and comparing raw memory blocks. These helpers centralize routine memory tasks and can be adapted for custom allocator hooks or debugging instrumentation.</p>
<p><var>void *</var> <code>r_mem_alloc</code>(<var>size_t sz</var>)</p>
<p>Allocates memory.</p>
<p><var>void *</var> <code>r_mem_dup</code>(<var>const void *src</var>, <var>size_t len</var>)</p>
<p>Duplicates memory.</p>
<p><var>int</var> <code>r_mem_cmp</code>(<var>const void *a</var>, <var>const void *b</var>, <var>size_t len</var>)</p>
<p>Compares memory regions.</p> <h2>FILES</h2>
<p>Simple filesystem helpers to check existence, read entire files into memory, and write buffers to disk. Intended for straightforward file I/O needs in tools and utilities.</p>
<p><var>bool</var> <code>r_file_exists</code>(<var>const char *str</var>)</p>
<p>Checks if a file exists.</p>
<p><var>char *</var> <code>r_file_slurp</code>(<var>const char *str</var>, <var>size_t *usz</var>)</p>
<p>Reads an entire file into memory.</p>
<p><var>bool</var> <code>r_file_dump</code>(<var>const char *file</var>, <var>const ut8 *buf</var>, <var>int len</var>, <var>bool append</var>)</p>
<p>Writes data to a file.</p> <h2>HEX</h2>
<p>Routines to convert between hexadecimal text and binary data, commonly used when presenting or parsing hex-encoded blobs.</p>
<p><var>int</var> <code>r_hex_str2bin</code>(<var>const char *str</var>, <var>ut8 *buf</var>)</p>
<p>Converts a hex string to binary.</p>
<p><var>char *</var> <code>r_hex_bin2str</code>(<var>const ut8 *bin</var>, <var>int len</var>)</p>
<p>Converts binary data to a hex string.</p> <h2>BASE64</h2>
<p>Utilities to encode binary data to base64 and decode it back, useful for transporting or embedding binary content in text contexts.</p>
<p><var>char *</var> <code>r_base64_encode</code>(<var>const ut8 *bin</var>, <var>int len</var>)</p>
<p>Encodes data to base64.</p>
<p><var>ut8 *</var> <code>r_base64_decode</code>(<var>const char *str</var>, <var>int *olen</var>)</p>
<p>Decodes base64 data.</p> <h2>TABLES</h2>
<p>Helpers for building textual tables: create table objects, add columns and rows, and format output for display when presenting structured, columnar data.</p>
<p><var>RTable *</var> <code>r_table_new</code>(<var>void</var>)</p>
<p>Creates a new table.</p>
<p><var>void</var> <code>r_table_add_column</code>(<var>RTable *t</var>, <var>RTableColumnType *type</var>, <var>const char *name</var>, <var>int maxwidth</var>)</p>
<p>Adds a column to a table.</p>
<p><var>void</var> <code>r_table_add_row</code>(<var>RTable *t</var>, <var>const char *name</var>, <var>...</var>)</p>
<p>Adds a row to a table.</p> <h2>GRAPHS</h2>
<p>APIs to build and traverse basic graph structures made of nodes and edges. Suitable for representing relationships, control-flow, or dependency graphs.</p>
<p><var>RGraph *</var> <code>r_graph_new</code>(<var>void</var>)</p>
<p>Creates a new graph.</p>
<p><var>RGraphNode *</var> <code>r_graph_add_node</code>(<var>RGraph *graph</var>, <var>void *data</var>)</p>
<p>Adds a node to a graph.</p>
<p><var>void</var> <code>r_graph_add_edge</code>(<var>RGraph *graph</var>, <var>RGraphNode *from</var>, <var>RGraphNode *to</var>)</p>
<p>Adds an edge between nodes.</p> <h2>QUEUES</h2>
<p>A compact FIFO queue API for enqueuing and dequeuing pointer elements; useful in producer/consumer patterns and simple task scheduling.</p>
<p><var>RQueue *</var> <code>r_queue_new</code>(<var>int n</var>)</p>
<p>Creates a new queue.</p>
<p><var>void</var> <code>r_queue_enqueue</code>(<var>RQueue *q</var>, <var>void *el</var>)</p>
<p>Enqueues an element.</p>
<p><var>void *</var> <code>r_queue_dequeue</code>(<var>RQueue *q</var>)</p>
<p>Dequeues an element.</p> <h2>STACKS</h2>
<p>A lightweight LIFO stack API for pushing and popping pointer elements, handy for depth-first traversals, undo stacks and transient state storage.</p>
<p><var>RStack *</var> <code>r_stack_new</code>(<var>ut32 n</var>)</p>
<p>Creates a new stack.</p>
<p><var>void</var> <code>r_stack_push</code>(<var>RStack *s</var>, <var>void *el</var>)</p>
<p>Pushes an element onto the stack.</p>
<p><var>void *</var> <code>r_stack_pop</code>(<var>RStack *s</var>)</p>
<p>Pops an element from the stack.</p> <h2>TIME</h2>
<p>Helpers to obtain timestamps and format them as human-readable strings, used for logging, profiling and displaying time-related information.</p>
<p><var>ut64</var> <code>r_time_now</code>(<var>void</var>)</p>
<p>Gets the current time in microseconds.</p>
<p><var>char *</var> <code>r_time_stamp_to_str</code>(<var>ut64 ts</var>)</p>
<p>Converts a timestamp to a string.</p> <h2>LOGGING</h2>
<p>Minimal logging helpers to emit error and informational messages, acting as thin wrappers for diagnostics and user-facing feedback.</p>
<p><var>void</var> <code>r_log_error</code>(<var>const char *fmt</var>, <var>...</var>)</p>
<p>Logs an error message.</p>
<p><var>void</var> <code>r_log_info</code>(<var>const char *fmt</var>, <var>...</var>)</p>
<p>Logs an info message.</p> <h2>EXAMPLES</h2>
<p>Number parsing:</p> <pre>RNum *num = r_num_new(NULL, NULL, NULL);
ut64 val = r_num_get(num, &quot;0x100&quot;);
r_num_free(num);</pre> <p>String manipulation:</p> <pre>char *str = r_str_new(&quot;hello&quot;);
str = r_str_append(str, &quot; world&quot;);</pre> <p>Buffer operations:</p> <pre>RBuffer *buf = r_buf_new();
r_buf_write(buf, data, len);
ut8 *read_data = malloc(len);
r_buf_read(buf, read_data, len);</pre> <p>List usage:</p> <pre>RList *list = r_list_new();
r_list_append(list, item);
void *first = r_list_get_n(list, 0);</pre> <h2>SEE ALSO</h2>
<p>r_types(3)</p>
