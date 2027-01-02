---
title: "rte_kvargs_get_with_value(3)"
name: "rte_kvargs_get_with_value"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_kvargs_get_with_value/"
description: "rte_kvargs.h"
---

<p>rte_kvargs.h</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct rte_kvargs_pair struct rte_kvargs</p><h3>Macros</h3><pre><code>#define RTE_KVARGS_MAX 32
#define RTE_KVARGS_PAIRS_DELIM ','
#define RTE_KVARGS_KV_DELIM '='</code></pre><h3>Typedefs</h3><pre><code>typedef int(* arg_handler_t) (const char *key, const char *value, void *opaque)</code></pre><h3>Functions</h3><pre><code>struct rte_kvargs * rte_kvargs_parse (const char *args, const char *const valid_keys[])
struct rte_kvargs * rte_kvargs_parse_delim (const char *args, const char *const valid_keys[], const char *valid_ends)
void rte_kvargs_free (struct rte_kvargs *kvlist)
const char * rte_kvargs_get (const struct rte_kvargs *kvlist, const char *key)
const char * rte_kvargs_get_with_value (const struct rte_kvargs *kvlist, const char *key, const char *value)
int rte_kvargs_process (const struct rte_kvargs *kvlist, const char *key_match, arg_handler_t handler, void *opaque_arg)
int rte_kvargs_process_opt (const struct rte_kvargs *kvlist, const char *key_match, arg_handler_t handler, void *opaque_arg)
unsigned rte_kvargs_count (const struct rte_kvargs *kvlist, const char *key_match)</code></pre><h2>Detailed Description</h2>
<p>RTE Argument parsing</p>

<p>This module can be used to parse arguments whose format is key1=value1,key2=value2,key3=value3,...</p>

<p>The same key can appear several times with the same or a different value. Indeed, the arguments are stored as a list of key/values associations and not as a dictionary.</p>

<p>This file provides some helpers that are especially used by virtual ethernet devices at initialization for arguments parsing.</p>
<p>Definition in file <b>rte_kvargs.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_KVARGS_MAX 32</h3>
<p>Maximum number of key/value associations</p>
<p>Definition at line <b>29</b> of file <b>rte_kvargs.h</b>.</p> <h3>#define RTE_KVARGS_PAIRS_DELIM ','</h3>
<p>separator character used between each pair</p>
<p>Definition at line <b>32</b> of file <b>rte_kvargs.h</b>.</p> <h3>#define RTE_KVARGS_KV_DELIM '='</h3>
<p>separator character used between key and value</p>
<p>Definition at line <b>35</b> of file <b>rte_kvargs.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* arg_handler_t) (const char *key, const char *value, void *opaque)</h3>
<p>Callback prototype used by <b>rte_kvargs_process()</b>.</p>

<p><b>Parameters</b></p>
<p><i>key</i> The key to consider, it will not be NULL.
<br/>
<i>value</i> The value corresponding to the key, it may be NULL (e.g. only with key)
<br/>
<i>opaque</i> An opaque pointer coming from the caller.</p>
<p><b>Returns</b></p> <ul> <li>&gt;=0 handle key success.</li> <li>&lt;0 on error.</li>
</ul> <p>Definition at line <b>50</b> of file <b>rte_kvargs.h</b>.</p> <h2>Function Documentation</h2> <h3>struct <b>rte_kvargs</b> * rte_kvargs_parse (const char * args, const char *const valid_keys[])</h3>
<p>Allocate a <b>rte_kvargs</b> and store key/value associations from a string</p>

<p>The function allocates and fills a <b>rte_kvargs</b> structure from a given string whose format is key1=value1,key2=value2,...</p>

<p>The structure can be freed with <b>rte_kvargs_free()</b>.</p>

<p><b>Parameters</b></p>
<p><i>args</i> The input string containing the key/value associations
<br/>
<i>valid_keys</i> A list of valid keys (table of const char *, the last must be NULL). This argument is ignored if NULL</p>
<p><b>Returns</b></p> <ul> <li>A pointer to an allocated <b>rte_kvargs</b> structure on success</li> <li>NULL on error</li>
</ul> <h3>struct <b>rte_kvargs</b> * rte_kvargs_parse_delim (const char * args, const char *const valid_keys[], const char * valid_ends)</h3>
<p>Allocate a <b>rte_kvargs</b> and store key/value associations from a string. This version will consider any byte from valid_ends as a possible terminating character, and will not parse beyond any of their occurrence.</p>

<p>The function allocates and fills an <b>rte_kvargs</b> structure from a given string whose format is key1=value1,key2=value2,...</p>

<p>The structure can be freed with <b>rte_kvargs_free()</b>.</p>

<p><b>Parameters</b></p>
<p><i>args</i> The input string containing the key/value associations
<br/>
<i>valid_keys</i> A list of valid keys (table of const char *, the last must be NULL). This argument is ignored if NULL
<br/>
<i>valid_ends</i> Acceptable terminating characters. If NULL, the behavior is the same as <b>rte_kvargs_parse</b><b>.</b></p>
<p><b>Returns</b></p> <ul> <li>A pointer to an allocated <b>rte_kvargs</b> structure on success</li> <li>NULL on error</li>
</ul> <h3>void rte_kvargs_free (struct <b>rte_kvargs</b> * kvlist)</h3>
<p>Free a <b>rte_kvargs</b> structure</p>

<p>Free a <b>rte_kvargs</b> structure previously allocated with <b>rte_kvargs_parse()</b>.</p>

<p><b>Parameters</b></p>
<p><i>kvlist</i> The <b>rte_kvargs</b> structure. No error if NULL.</p> <h3>const char * rte_kvargs_get (const struct <b>rte_kvargs</b> * kvlist, const char * key)</h3>
<p>Get the value associated with a given key.</p>

<p>If multiple keys match, the value of the first one is returned.</p>

<p>The memory returned is allocated as part of the <b>rte_kvargs</b> structure, it must never be modified.</p>

<p><b>Parameters</b></p>
<p><i>kvlist</i> A list of <b>rte_kvargs</b> pair of 'key=value'.
<br/>
<i>key</i> The matching key.</p>
<p><b>Returns</b></p>
<p>NULL if no key matches the input, a value associated with a matching key otherwise.</p> <h3>const char * rte_kvargs_get_with_value (const struct <b>rte_kvargs</b> * kvlist, const char * key, const char * value)</h3>
<p>Get the value associated with a given key and value.</p>

<p>Find the first entry in the kvlist whose key and value match the ones passed as argument.</p>

<p>The memory returned is allocated as part of the <b>rte_kvargs</b> structure, it must never be modified.</p>

<p><b>Parameters</b></p>
<p><i>kvlist</i> A list of <b>rte_kvargs</b> pair of 'key=value'.
<br/>
<i>key</i> The matching key. If NULL, any key will match.
<br/>
<i>value</i> The matching value. If NULL, any value will match.</p>
<p><b>Returns</b></p>
<p>NULL if no key matches the input, a value associated with a matching key otherwise.</p> <h3>int rte_kvargs_process (const struct <b>rte_kvargs</b> * kvlist, const char * key_match, <b>arg_handler_t</b> handler, void * opaque_arg)</h3>
<p>Call a handler function for each key=value matching the key</p>

<p>For each key=value association that matches the given key, calls the handler function with the for a given arg_name passing the value on the dictionary for that key and a given extra argument.</p>

<p><b>Note</b></p>
<p>Compared to</p>
<p><b>See also</b></p>
<p><b>rte_kvargs_process_opt</b>, this API will return -1 when handle only-key case (that is the matched key's value is NULL).</p>
<p><b>Parameters</b></p>
<p><i>kvlist</i> The <b>rte_kvargs</b> structure.
<br/>
<i>key_match</i> The key on which the handler should be called, or NULL to process handler on all associations
<br/>
<i>handler</i> The function to call for each matching key
<br/>
<i>opaque_arg</i> A pointer passed unchanged to the handler</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>Negative on error</li>
</ul> <h3>int rte_kvargs_process_opt (const struct <b>rte_kvargs</b> * kvlist, const char * key_match, <b>arg_handler_t</b> handler, void * opaque_arg)</h3>
<p>Call a handler function for each key=value or only-key matching the key</p>

<p>For each key=value or only-key association that matches the given key, calls the handler function with the for a given arg_name passing the value on the dictionary for that key and a given extra argument.</p>

<p><b>Parameters</b></p>
<p><i>kvlist</i> The <b>rte_kvargs</b> structure.
<br/>
<i>key_match</i> The key on which the handler should be called, or NULL to process handler on all associations
<br/>
<i>handler</i> The function to call for each matching key
<br/>
<i>opaque_arg</i> A pointer passed unchanged to the handler</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>Negative on error</li>
</ul> <h3>unsigned rte_kvargs_count (const struct <b>rte_kvargs</b> * kvlist, const char * key_match)</h3>
<p>Count the number of associations matching the given key</p>

<p><b>Parameters</b></p>
<p><i>kvlist</i> The <b>rte_kvargs</b> structure
<br/>
<i>key_match</i> The key that should match, or NULL to count all associations</p>
<p><b>Returns</b></p>
<p>The number of entries</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
