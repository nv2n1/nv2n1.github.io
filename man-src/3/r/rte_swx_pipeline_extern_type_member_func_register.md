---
title: "rte_swx_pipeline_extern_type_member_func_register(3)"
name: "rte_swx_pipeline_extern_type_member_func_register"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_pipeline_extern_type_member_func_register/"
description: "rte_swx_pipeline.h"
---

<p>rte_swx_pipeline.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;rte_compat.h&gt;
#include 'rte_swx_port.h'
#include 'rte_swx_table.h'
#include 'rte_swx_extern.h'</code></pre><h3>Data Structures</h3><p>struct rte_swx_pipeline_mirroring_params struct rte_swx_field_params struct rte_swx_match_field_params struct rte_swx_pipeline_table_params struct rte_swx_pipeline_selector_params struct rte_swx_pipeline_learner_params</p><h3>Macros</h3><pre><code>#define RTE_SWX_NAME_SIZE 64
#define RTE_SWX_INSTRUCTION_SIZE 256
#define RTE_SWX_INSTRUCTION_TOKENS_MAX 16
#define RTE_SWX_PACKET_MIRRORING_SLOTS_DEFAULT 4
#define RTE_SWX_PACKET_MIRRORING_SESSIONS_DEFAULT 64</code></pre><h3>Functions</h3><pre><code>__rte_experimental struct rte_swx_pipeline * rte_swx_pipeline_find (const char *name)
__rte_experimental int rte_swx_pipeline_config (struct rte_swx_pipeline **p, const char *name, int numa_node)
__rte_experimental int rte_swx_pipeline_port_in_type_register (struct rte_swx_pipeline *p, const char *name, struct rte_swx_port_in_ops *ops)
__rte_experimental int rte_swx_pipeline_port_in_config (struct rte_swx_pipeline *p, uint32_t port_id, const char *port_type_name, void *args)
__rte_experimental int rte_swx_pipeline_port_out_type_register (struct rte_swx_pipeline *p, const char *name, struct rte_swx_port_out_ops *ops)
__rte_experimental int rte_swx_pipeline_port_out_config (struct rte_swx_pipeline *p, uint32_t port_id, const char *port_type_name, void *args)
__rte_experimental int rte_swx_pipeline_mirroring_config (struct rte_swx_pipeline *p, struct rte_swx_pipeline_mirroring_params *params)
__rte_experimental int rte_swx_pipeline_extern_type_register (struct rte_swx_pipeline *p, const char *name, const char *mailbox_struct_type_name, rte_swx_extern_type_constructor_t constructor, rte_swx_extern_type_destructor_t destructor)
__rte_experimental int rte_swx_pipeline_extern_type_member_func_register (struct rte_swx_pipeline *p, const char *extern_type_name, const char *name, rte_swx_extern_type_member_func_t member_func)
__rte_experimental int rte_swx_pipeline_extern_object_config (struct rte_swx_pipeline *p, const char *extern_type_name, const char *name, const char *args)
__rte_experimental int rte_swx_pipeline_extern_func_register (struct rte_swx_pipeline *p, const char *name, const char *mailbox_struct_type_name, rte_swx_extern_func_t func)
__rte_experimental int rte_swx_pipeline_hash_func_register (struct rte_swx_pipeline *p, const char *name, rte_swx_hash_func_t func)
__rte_experimental int rte_swx_pipeline_rss_config (struct rte_swx_pipeline *p, const char *name)
__rte_experimental int rte_swx_pipeline_struct_type_register (struct rte_swx_pipeline *p, const char *name, struct rte_swx_field_params *fields, uint32_t n_fields, int last_field_has_variable_size)
__rte_experimental int rte_swx_pipeline_packet_header_register (struct rte_swx_pipeline *p, const char *name, const char *struct_type_name)
__rte_experimental int rte_swx_pipeline_packet_metadata_register (struct rte_swx_pipeline *p, const char *struct_type_name)
__rte_experimental int rte_swx_pipeline_action_config (struct rte_swx_pipeline *p, const char *name, const char *args_struct_type_name, const char **instructions, uint32_t n_instructions)
__rte_experimental int rte_swx_pipeline_table_type_register (struct rte_swx_pipeline *p, const char *name, enum rte_swx_table_match_type match_type, struct rte_swx_table_ops *ops)
__rte_experimental int rte_swx_pipeline_table_config (struct rte_swx_pipeline *p, const char *name, struct rte_swx_pipeline_table_params *params, const char *recommended_table_type_name, const char *args, uint32_t size)
__rte_experimental int rte_swx_pipeline_selector_config (struct rte_swx_pipeline *p, const char *name, struct rte_swx_pipeline_selector_params *params)
__rte_experimental int rte_swx_pipeline_learner_config (struct rte_swx_pipeline *p, const char *name, struct rte_swx_pipeline_learner_params *params, uint32_t size, uint32_t *timeout, uint32_t n_timeouts)
__rte_experimental int rte_swx_pipeline_regarray_config (struct rte_swx_pipeline *p, const char *name, uint32_t size, uint64_t init_val)
__rte_experimental int rte_swx_pipeline_metarray_config (struct rte_swx_pipeline *p, const char *name, uint32_t size)
__rte_experimental int rte_swx_pipeline_instructions_config (struct rte_swx_pipeline *p, const char **instructions, uint32_t n_instructions)
__rte_experimental int rte_swx_pipeline_build (struct rte_swx_pipeline *p)
__rte_experimental int rte_swx_pipeline_codegen (FILE *spec_file, FILE *code_file, uint32_t *err_line, const char **err_msg)
__rte_experimental int rte_swx_pipeline_build_from_lib (struct rte_swx_pipeline **p, const char *name, const char *lib_file_name, FILE *iospec_file, int numa_node)
__rte_experimental void rte_swx_pipeline_run (struct rte_swx_pipeline *p, uint32_t n_instructions)
__rte_experimental void rte_swx_pipeline_flush (struct rte_swx_pipeline *p)
__rte_experimental void rte_swx_pipeline_free (struct rte_swx_pipeline *p)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Pipeline</p>
<p>Definition in file <b>rte_swx_pipeline.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SWX_NAME_SIZE 64</h3>
<p>Name size.</p>
<p>Definition at line <b>27</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>#define RTE_SWX_INSTRUCTION_SIZE 256</h3>
<p>Instruction size.</p>
<p>Definition at line <b>32</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>#define RTE_SWX_INSTRUCTION_TOKENS_MAX 16</h3>
<p>Instruction tokens.</p>
<p>Definition at line <b>37</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>#define RTE_SWX_PACKET_MIRRORING_SLOTS_DEFAULT 4</h3>
<p>Default number of packet mirroring slots.</p>
<p>Definition at line <b>184</b> of file <b>rte_swx_pipeline.h</b>.</p> <h3>#define RTE_SWX_PACKET_MIRRORING_SESSIONS_DEFAULT 64</h3>
<p>Default maximum number of packet mirroring sessions.</p>
<p>Definition at line <b>189</b> of file <b>rte_swx_pipeline.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental struct rte_swx_pipeline * rte_swx_pipeline_find (const char * name)</h3>
<p>Pipeline find</p>

<p><b>Parameters</b></p>
<p><i>name</i> Pipeline name.</p>
<p><b>Returns</b></p>
<p>Valid pipeline handle if found or NULL otherwise.</p> <h3>__rte_experimental int rte_swx_pipeline_config (struct rte_swx_pipeline ** p, const char * name, int numa_node)</h3>
<p>Pipeline configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle. Must point to valid memory. Contains valid pipeline handle when the function returns successfully.
<br/>
<i>name</i> Pipeline unique name.
<br/>
<i>numa_node</i> Non-Uniform Memory Access (NUMA) node.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Pipeline with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_port_in_type_register (struct rte_swx_pipeline * p, const char * name, struct <b>rte_swx_port_in_ops</b> * ops)</h3>
<p>Pipeline input port type register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Input port type name.
<br/>
<i>ops</i> Input port type operations.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Input port type with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_port_in_config (struct rte_swx_pipeline * p, uint32_t port_id, const char * port_type_name, void * args)</h3>
<p>Pipeline input port configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>port_id</i> Input port ID.
<br/>
<i>port_type_name</i> Existing input port type name.
<br/>
<i>args</i> Input port creation arguments.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -ENODEV: Input port object creation error.</p> <h3>__rte_experimental int rte_swx_pipeline_port_out_type_register (struct rte_swx_pipeline * p, const char * name, struct <b>rte_swx_port_out_ops</b> * ops)</h3>
<p>Pipeline output port type register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Output port type name.
<br/>
<i>ops</i> Output port type operations.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Output port type with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_port_out_config (struct rte_swx_pipeline * p, uint32_t port_id, const char * port_type_name, void * args)</h3>
<p>Pipeline output port configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>port_id</i> Output port ID.
<br/>
<i>port_type_name</i> Existing output port type name.
<br/>
<i>args</i> Output port creation arguments.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -ENODEV: Output port object creation error.</p> <h3>__rte_experimental int rte_swx_pipeline_mirroring_config (struct rte_swx_pipeline * p, struct <b>rte_swx_pipeline_mirroring_params</b> * params)</h3>
<p>Packet mirroring configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>params</i> Packet mirroring parameters.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough memory; -EEXIST: Pipeline was already built successfully.</p> <h3>__rte_experimental int rte_swx_pipeline_extern_type_register (struct rte_swx_pipeline * p, const char * name, const char * mailbox_struct_type_name, <b>rte_swx_extern_type_constructor_t</b> constructor, <b>rte_swx_extern_type_destructor_t</b> destructor)</h3>
<p>Pipeline extern type register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Extern type name.
<br/>
<i>mailbox_struct_type_name</i> Name of existing struct type used to define the mailbox size and layout for the extern objects that are instances of this type. Each extern object gets its own mailbox, which is used to pass the input arguments to the member functions and retrieve the output results.
<br/>
<i>constructor</i> Function used to create the extern objects that are instances of this type.
<br/>
<i>destructor</i> Function used to free the extern objects that are instances of this type.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Extern type with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_extern_type_member_func_register (struct rte_swx_pipeline * p, const char * extern_type_name, const char * name, <b>rte_swx_extern_type_member_func_t</b> member_func)</h3>
<p>Pipeline extern type member function register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>extern_type_name</i> Existing extern type name.
<br/>
<i>name</i> Name for the new member function to be added to the extern type.
<br/>
<i>member_func</i> The new member function.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Member function with this name already exists for this type; -ENOSPC: Maximum number of member functions reached for this type.</p> <h3>__rte_experimental int rte_swx_pipeline_extern_object_config (struct rte_swx_pipeline * p, const char * extern_type_name, const char * name, const char * args)</h3>
<p>Pipeline extern object configure</p>

<p>Instantiate a given extern type to create new extern object.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>extern_type_name</i> Existing extern type name.
<br/>
<i>name</i> Name for the new object instantiating the extern type.
<br/>
<i>args</i> Extern object constructor arguments.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Extern object with this name already exists; -ENODEV: Extern object constructor error.</p> <h3>__rte_experimental int rte_swx_pipeline_extern_func_register (struct rte_swx_pipeline * p, const char * name, const char * mailbox_struct_type_name, <b>rte_swx_extern_func_t</b> func)</h3>
<p>Pipeline extern function register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Extern function name.
<br/>
<i>mailbox_struct_type_name</i> Name of existing struct type used to define the mailbox size and layout for this extern function. The mailbox is used to pass the input arguments to the extern function and retrieve the output results.
<br/>
<i>func</i> The extern function.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Extern function with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_hash_func_register (struct rte_swx_pipeline * p, const char * name, <b>rte_swx_hash_func_t</b> func)</h3>
<p>Pipeline hash function register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Hash function name.
<br/>
<i>func</i> Hash function.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Hash function with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_rss_config (struct rte_swx_pipeline * p, const char * name)</h3>
<p>Pipeline Receive Side Scaling (RSS) object configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Name for the new RSS object.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: RSS object with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_struct_type_register (struct rte_swx_pipeline * p, const char * name, struct <b>rte_swx_field_params</b> * fields, uint32_t n_fields, int last_field_has_variable_size)</h3>
<p>Pipeline struct type register</p>

<p>Structs are used extensively in many part of the pipeline to define the size and layout of a specific memory piece such as: headers, meta-data, action data stored in a table entry, mailboxes for extern objects and functions. Similar to C language structs, they are a well defined sequence of fields, with each field having a unique name and a constant size.</p>

<p>In order to use structs to express variable size packet headers such as IPv4 with options, it is allowed for the last field of the struct type to have a variable size between 0 and <i>n_bits</i> bits, with the actual size of this field determined at run-time for each packet. This struct feature is restricted to just a few selected instructions that deal with packet headers, so a typical struct generally has a constant size that is fully known when its struct type is registered.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Struct type name.
<br/>
<i>fields</i> The sequence of struct fields.
<br/>
<i>n_fields</i> The number of struct fields.
<br/>
<i>last_field_has_variable_size</i> If non-zero (true), then the last field has a variable size between 0 and <i>n_bits</i> bits, with its actual size determined at run-time for each packet. If zero (false), then the last field has a constant size of <i>n_bits</i> bits.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Struct type with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_packet_header_register (struct rte_swx_pipeline * p, const char * name, const char * struct_type_name)</h3>
<p>Pipeline packet header register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Header name.
<br/>
<i>struct_type_name</i> The struct type instantiated by this packet header.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Header with this name already exists; -ENOSPC: Maximum number of headers reached for the pipeline.</p> <h3>__rte_experimental int rte_swx_pipeline_packet_metadata_register (struct rte_swx_pipeline * p, const char * struct_type_name)</h3>
<p>Pipeline packet meta-data register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>struct_type_name</i> The struct type instantiated by the packet meta-data.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument.</p> <h3>__rte_experimental int rte_swx_pipeline_action_config (struct rte_swx_pipeline * p, const char * name, const char * args_struct_type_name, const char ** instructions, uint32_t n_instructions)</h3>
<p>Instruction operands:</p>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>|     | Description               | Format           | DST | SRC |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| hdr | Header                    | h.header         |     |     |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| act | Action                    | ACTION           |     |     |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| tbl | Table                     | TABLE            |     |     |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| H   | Header field              | h.header.field   | YES | YES |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| M   | Meta-data field           | m.field          | YES | YES |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| E   | Extern obj mailbox field  | e.ext_obj.field  | YES | YES |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| F   | Extern func mailbox field | f.ext_func.field | YES | YES |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| T   | Table action data field   | t.header.field   | NO  | YES |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>

<pre>| I   | Immediate value (64-bit)  | h.header.field   | NO  | YES |</pre>

<pre>+-----+---------------------------+------------------+-----+-----+</pre>
<p>Instruction set:</p>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| Instr.     | Instruction          | Instruction       | 1st  | 2nd    |</pre>

<pre>| Name       | Description          | Format            | opnd.| opnd.  |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| rx         | Receive one pkt      | rx m.port_in      | M    |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| tx         | Transmit one pkt     | tx m.port_out     | M    |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| extract    | Extract one hdr      | extract h.hdr     | hdr  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| emit       | Emit one hdr         | emit h.hdr        | hdr  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| validate   | Validate one hdr     | validate h.hdr    | hdr  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| invalidate | Invalidate one hdr   | invalidate h.hdr  | hdr  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| mov        | dst = src            | mov dst src       | HMEF | HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| add        | dst += src           | add dst src       | HMEF | HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| sub        | dst -= src           | add dst src       | HMEF | HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| ckadd      | Checksum add: dst =  | add dst src       | HMEF | HMEFTI |</pre>

<pre>|            | dst '+ src[0:1] '+   |                   |      | or hdr |</pre>

<pre>|            | src[2:3] '+ ...      |                   |      |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| cksub      | Checksum subtract:   | add dst src       | HMEF | HMEFTI |</pre>

<pre>|            | dst = dst '- src     |                   |      |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| and        | dst &amp;= src           | and dst src       | HMEF | HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| or         | dst |= src           | or  dst src       | HMEF | HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| xor        | dst ^= src           | xor dst src       | HMEF | HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| shl        | dst &lt;&lt;= src          | shl dst src       | HMEF | HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| shr        | dst &gt;&gt;= src          | shr dst src       | HMEF | HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| table      | Table lookup         | table TABLE       | tbl  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| extern     | Ext obj member func  | extern e.obj.mfunc| ext  |        |</pre>

<pre>|            | call or ext func call| extern f.func     |      |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmp        | Unconditional jump   | jmp LABEL         |      |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmpv       | Jump if hdr is valid | jmpv LABEL h.hdr  | hdr  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmpnv      | Jump if hdr is inval | jmpnv LABEL h.hdr | hdr  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmph       | Jump if tbl lkp hit  | jmph LABEL        |      |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmpnh      | Jump if tbl lkp miss | jmpnh LABEL       |      |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmpa       | Jump if action run   | jmpa LABEL ACTION | act  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmpna      | Jump if act not run  | jmpna LABEL ACTION| act  |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmpeq      | Jump if (a == b)     | jmpeq LABEL a b   | HMEFT| HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmpneq     | Jump if (a != b)     | jmpneq LABEL a b  | HMEFT| HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmplt      | Jump if (a &lt; b)      | jmplt LABEL a b   | HMEFT| HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| jmpgt      | Jump if (a &gt; b)      | jmpgt LABEL a b   | HMEFT| HMEFTI |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>

<pre>| return     | Return from action   | return            |      |        |</pre>

<pre>+------------+----------------------+-------------------+------+--------+</pre>
<p>At initialization time, the pipeline and action instructions (including the symbolic name operands) are translated to internal data structures that are used at run-time. Pipeline action configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Action name.
<br/>
<i>args_struct_type_name</i> The struct type instantiated by the action data. The action data represent the action arguments that are stored in the table entry together with the action ID. Set to NULL when the action does not have any arguments.
<br/>
<i>instructions</i> Action instructions.
<br/>
<i>n_instructions</i> Number of action instructions.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Action with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_table_type_register (struct rte_swx_pipeline * p, const char * name, enum <b>rte_swx_table_match_type</b> match_type, struct <b>rte_swx_table_ops</b> * ops)</h3>
<p>Pipeline table type register</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Table type name.
<br/>
<i>match_type</i> Match type implemented by the new table type.
<br/>
<i>ops</i> Table type operations.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Table type with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_table_config (struct rte_swx_pipeline * p, const char * name, struct <b>rte_swx_pipeline_table_params</b> * params, const char * recommended_table_type_name, const char * args, uint32_t size)</h3>
<p>Pipeline table configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Table name.
<br/>
<i>params</i> Table parameters.
<br/>
<i>recommended_table_type_name</i> Recommended table type. Typically set to NULL. Useful as guidance when there are multiple table types registered for the match type of the table, as determined from the table match fields specification. Silently ignored if the recommended table type does not exist or it serves a different match type.
<br/>
<i>args</i> Table creation arguments.
<br/>
<i>size</i> Guideline on maximum number of table entries.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Table with this name already exists; -ENODEV: Table creation error.</p> <h3>__rte_experimental int rte_swx_pipeline_selector_config (struct rte_swx_pipeline * p, const char * name, struct <b>rte_swx_pipeline_selector_params</b> * params)</h3>
<p>Pipeline selector table configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Selector table name.
<br/>
<i>params</i> Selector table parameters.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Selector table with this name already exists; -ENODEV: Selector table creation error.</p> <h3>__rte_experimental int rte_swx_pipeline_learner_config (struct rte_swx_pipeline * p, const char * name, struct <b>rte_swx_pipeline_learner_params</b> * params, uint32_t size, uint32_t * timeout, uint32_t n_timeouts)</h3>
<p>Pipeline learner table configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Learner table name.
<br/>
<i>params</i> Learner table parameters.
<br/>
<i>size</i> The maximum number of table entries. Must be non-zero.
<br/>
<i>timeout</i> Array of possible table entry timeouts in seconds. Must be non-NULL.
<br/>
<i>n_timeouts</i> Number of elements in the <i>timeout</i> array.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Learner table with this name already exists; -ENODEV: Learner table creation error.</p> <h3>__rte_experimental int rte_swx_pipeline_regarray_config (struct rte_swx_pipeline * p, const char * name, uint32_t size, uint64_t init_val)</h3>
<p>Pipeline register array configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Register array name.
<br/>
<i>size</i> Number of registers in the array. Each register is 64-bit in size.
<br/>
<i>init_val</i> Initial value for every register in the array. The recommended value is 0.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Register array with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_metarray_config (struct rte_swx_pipeline * p, const char * name, uint32_t size)</h3>
<p>Pipeline meter array configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>name</i> Meter array name.
<br/>
<i>size</i> Number of meters in the array. Each meter in the array implements the Two Rate Three Color Marker (trTCM) algorithm, as specified by RFC 2698.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Meter array with this name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_instructions_config (struct rte_swx_pipeline * p, const char ** instructions, uint32_t n_instructions)</h3>
<p>Pipeline instructions configure</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>instructions</i> Pipeline instructions.
<br/>
<i>n_instructions</i> Number of pipeline instructions.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory.</p> <h3>__rte_experimental int rte_swx_pipeline_build (struct rte_swx_pipeline * p)</h3>
<p>Pipeline build</p>

<p>Once called, the pipeline build operation marks the end of pipeline configuration. At this point, all the internal data structures needed to run the pipeline are built.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Pipeline was already built successfully.</p> <h3>__rte_experimental int rte_swx_pipeline_codegen (FILE * spec_file, FILE * code_file, uint32_t * err_line, const char ** err_msg)</h3>
<p>Pipeline C code generate based on input specification file</p>

<p><b>Parameters</b></p>
<p><i>spec_file</i> Pipeline specification file (.spec) provided as input.
<br/>
<i>code_file</i> Pipeline C language file (.c) to be generated.
<br/>
<i>err_line</i> In case of error and non-NULL, the line number within the <i>spec</i> file where the error occurred. The first line number in the file is 1.
<br/>
<i>err_msg</i> In case of error and non-NULL, the error message.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Resource with the same name already exists.</p> <h3>__rte_experimental int rte_swx_pipeline_build_from_lib (struct rte_swx_pipeline ** p, const char * name, const char * lib_file_name, FILE * iospec_file, int numa_node)</h3>
<p>Pipeline build from shared object library</p>

<p>The shared object library must be built from the C language source code file previously generated by the <b>rte_swx_pipeline_codegen()</b> API function.</p>

<p>The pipeline I/O specification file defines the I/O ports of the pipeline.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle. Must point to valid memory. Contains valid pipeline handle when the function returns successfully.
<br/>
<i>name</i> Pipeline unique name.
<br/>
<i>lib_file_name</i> Shared object library file name.
<br/>
<i>iospec_file</i> Pipeline I/O specification file.
<br/>
<i>numa_node</i> Non-Uniform Memory Access (NUMA) node.</p>
<p><b>Returns</b></p>
<p>0 on success or the following error codes otherwise: -EINVAL: Invalid argument; -ENOMEM: Not enough space/cannot allocate memory; -EEXIST: Pipeline with this name already exists; -ENODEV: Extern object or table creation error.</p> <h3>__rte_experimental void rte_swx_pipeline_run (struct rte_swx_pipeline * p, uint32_t n_instructions)</h3>
<p>Pipeline run</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.
<br/>
<i>n_instructions</i> Number of instructions to execute.</p> <h3>__rte_experimental void rte_swx_pipeline_flush (struct rte_swx_pipeline * p)</h3>
<p>Pipeline flush</p>

<p>Flush all output ports of the pipeline.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle. If p is NULL, no operation is performed.</p> <h3>__rte_experimental void rte_swx_pipeline_free (struct rte_swx_pipeline * p)</h3>
<p>Pipeline free</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pipeline handle.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
