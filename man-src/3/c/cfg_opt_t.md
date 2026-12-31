---

title: "cfg_opt_t(3)"
name: "cfg_opt_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cfg_opt_t/"
description: "cfg_opt_t – Data structure holding information about an option."
---

<p>cfg_opt_t – Data structure holding information about an option.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;confuse.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name The name of the option. char * comment Optional comment/annotation. cfg_type_t type Type of option. unsigned int nvalues Number of values parsed. cfg_value_t ** values Array of found values. cfg_flag_t flags Flags. cfg_opt_t * subopts Suboptions (only applies to sections). cfg_defvalue_t def Default value. cfg_func_t func Function callback for CFGT_FUNC options. cfg_simple_t simple_value Pointer to user-specified variable to store simple values (created with the CFG_SIMPLE_* initializers). cfg_callback_t parsecb Value parsing callback function. cfg_validate_callback_t validcb Value validating parsing callback function. cfg_validate_callback2_t validcb2 Value validating set callback function. cfg_print_func_t pf print callback function cfg_free_func_t freecb user-defined memory release function</p><h2>Detailed Description</h2>
<p>Data structure holding information about an option.</p>
<p>The value(s) are stored as an array of fundamental values (strings, numbers, etc).</p>
<p><b>Examples</b> <br/> <b>addsec.c</b>, <b>cli.c</b>, <b>deprecated.c</b>, <b>env.c</b>, <b>ftpconf.c</b>, <b>nested.c</b>, <b>parsebuf.c</b>, <b>reread.c</b>, and <b>simple.c</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libConfuse from the source code.</p>
