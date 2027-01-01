---
title: "RTE_ACL_CLASSIFY_AVX512X32(3)"
name: "rte_acl_classify_avx512x32"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_acl_classify_avx512x32/"
description: "rte_acl.h"
---

<p>rte_acl.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_acl_osdep.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_acl_field_def struct rte_acl_config struct rte_acl_field struct rte_acl_rule_data struct rte_acl_param</p><h3>Macros</h3><pre><code>#define RTE_ACL_RULE_DEF(name, fld_num)
#define RTE_ACL_NAMESIZE 32</code></pre><h3>Enumerations</h3><p>enum rte_acl_classify_alg { }</p><h3>Functions</h3><pre><code>void rte_acl_free (struct rte_acl_ctx *ctx)
struct rte_acl_ctx * rte_acl_create (const struct rte_acl_param *param) __rte_malloc __rte_dealloc(rte_acl_free
struct rte_acl_ctx struct rte_acl_ctx * rte_acl_find_existing (const char *name)
int rte_acl_add_rules (struct rte_acl_ctx *ctx, const struct rte_acl_rule *rules, uint32_t num)
void rte_acl_reset_rules (struct rte_acl_ctx *ctx)
int rte_acl_build (struct rte_acl_ctx *ctx, const struct rte_acl_config *cfg)
void rte_acl_reset (struct rte_acl_ctx *ctx)
int rte_acl_classify (const struct rte_acl_ctx *ctx, const uint8_t **data, uint32_t *results, uint32_t num, uint32_t categories)
int rte_acl_classify_alg (const struct rte_acl_ctx *ctx, const uint8_t **data, uint32_t *results, uint32_t num, uint32_t categories, enum rte_acl_classify_alg alg)
void rte_acl_dump (const struct rte_acl_ctx *ctx)
void rte_acl_list_dump (void)</code></pre><h2>Detailed Description</h2>
<p>RTE Classifier.</p>
<p>Definition in file <b>rte_acl.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_ACL_RULE_DEF( name, fld_num)</h3>
<p><b>Value:</b></p>
<pre>    struct name {\
    struct rte_acl_rule_data data;               \
    struct rte_acl_field field[fld_num];         \
}</pre>

<p>Defines single ACL rule. data - miscellaneous data for the rule. field[] - value and mask or range for each field.</p>
<p>Definition at line <b>112</b> of file <b>rte_acl.h</b>.</p> <h3>#define RTE_ACL_NAMESIZE 32</h3>
<p>Max number of characters in name.</p>
<p>Definition at line <b>124</b> of file <b>rte_acl.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_acl_classify_alg</b></h3>
<p>Available implementations of ACL classify.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ACL_CLASSIFY_SCALAR </i></b></dt> 
<dd>generic implementation.</dd> 
<dt><b><i>RTE_ACL_CLASSIFY_SSE </i></b></dt> 
<dd>requires SSE4.1 support.</dd> 
<dt><b><i>RTE_ACL_CLASSIFY_AVX2 </i></b></dt> 
<dd>requires AVX2 support.</dd> 
<dt><b><i>RTE_ACL_CLASSIFY_NEON </i></b></dt> 
<dd>requires NEON support.</dd> 
<dt><b><i>RTE_ACL_CLASSIFY_ALTIVEC </i></b></dt> 
<dd>requires ALTIVEC support.</dd> 
<dt><b><i>RTE_ACL_CLASSIFY_AVX512X16 </i></b></dt> 
<dd>requires AVX512 support.</dd> 
<dt><b><i>RTE_ACL_CLASSIFY_AVX512X32 </i></b></dt> 
<dd>requires AVX512 support.</dd>
</dl>
<p>Definition at line <b>242</b> of file <b>rte_acl.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_acl_free (struct rte_acl_ctx * ctx)</h3>
<p>De-allocate all memory used by ACL context.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> ACL context to free If ctx is NULL, no operation is performed.</p> <h3>struct rte_acl_ctx * rte_acl_create (const struct <b>rte_acl_param</b> * param)</h3>
<p>Create a new ACL context.</p>

<p><b>Parameters</b></p>
<p><i>param</i> Parameters used to create and initialise the ACL context.</p>
<p><b>Returns</b></p>
<p>Pointer to ACL context structure that is used in future ACL operations, or NULL on error, with error code set in rte_errno. Possible rte_errno errors include:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - invalid parameter passed to function</dd>
</dl> <h3>struct rte_acl_ctx struct rte_acl_ctx * rte_acl_find_existing (const char * name)</h3>
<p>Find an existing ACL context object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the ACL context as passed to <b>rte_acl_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to ACL context or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - value not available for return</dd>
</dl> <h3>int rte_acl_add_rules (struct rte_acl_ctx * ctx, const struct rte_acl_rule * rules, uint32_t num)</h3>
<p>Add rules to an existing ACL context. This function is not multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> ACL context to add patterns to.
<br/>
<i>rules</i> Array of rules to add to the ACL context. Note that all fields in rte_acl_rule structures are expected to be in host byte order. Each rule expected to be in the same format and not exceed size specified at ACL context creation time.
<br/>
<i>num</i> Number of elements in the input array of rules.</p>
<p><b>Returns</b></p> <ul> <li>-ENOMEM if there is no space in the ACL context for these rules.</li> <li>-EINVAL if the parameters are invalid.</li> <li>Zero if operation completed successfully.</li>
</ul> <h3>void rte_acl_reset_rules (struct rte_acl_ctx * ctx)</h3>
<p>Delete all rules from the ACL context. This function is not multi-thread safe. Note that internal run-time structures are not affected.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> ACL context to delete rules from.</p> <h3>int rte_acl_build (struct rte_acl_ctx * ctx, const struct <b>rte_acl_config</b> * cfg)</h3>
<p>Analyze set of rules and build required internal run-time structures. This function is not multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> ACL context to build.
<br/>
<i>cfg</i> Pointer to struct <b>rte_acl_config</b> - defines build parameters.</p>
<p><b>Returns</b></p> <ul> <li>-ENOMEM if couldn't allocate enough memory.</li> <li>-EINVAL if the parameters are invalid.</li> <li>Negative error code if operation failed.</li> <li>Zero if operation completed successfully.</li>
</ul> <h3>void rte_acl_reset (struct rte_acl_ctx * ctx)</h3>
<p>Delete all rules from the ACL context and destroy all internal run-time structures. This function is not multi-thread safe.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> ACL context to reset.</p> <h3>int rte_acl_classify (const struct rte_acl_ctx * ctx, const uint8_t ** data, uint32_t * results, uint32_t num, uint32_t categories) [extern]</h3>
<p>Perform search for a matching ACL rule for each input data buffer. Each input data buffer can have up to <i>categories</i> matches. That implies that results array should be big enough to hold (categories * num) elements. Also categories parameter should be either one or multiple of RTE_ACL_RESULTS_MULTIPLIER and can't be bigger than RTE_ACL_MAX_CATEGORIES. If more than one rule is applicable for given input buffer and given category, then rule with highest priority will be returned as a match. Note, that it is a caller's responsibility to ensure that input parameters are valid and point to correct memory locations.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> ACL context to search with.
<br/>
<i>data</i> Array of pointers to input data buffers to perform search. Note that all fields in input data buffers supposed to be in network byte order (MSB).
<br/>
<i>results</i> Array of search results, <i>categories</i> results per each input data buffer.
<br/>
<i>num</i> Number of elements in the input data buffers array.
<br/>
<i>categories</i> Number of maximum possible matches for each input buffer, one possible match per category.</p>
<p><b>Returns</b></p>
<p>zero on successful completion. -EINVAL for incorrect arguments.</p> <h3>int <b>rte_acl_classify_alg</b> (const struct rte_acl_ctx * ctx, const uint8_t ** data, uint32_t * results, uint32_t num, uint32_t categories, enum <b>rte_acl_classify_alg</b> alg) [extern]</h3>
<p>Perform search using specified algorithm for a matching ACL rule for each input data buffer. Each input data buffer can have up to <i>categories</i> matches. That implies that results array should be big enough to hold (categories * num) elements. Also categories parameter should be either one or multiple of RTE_ACL_RESULTS_MULTIPLIER and can't be bigger than RTE_ACL_MAX_CATEGORIES. If more than one rule is applicable for given input buffer and given category, then rule with highest priority will be returned as a match. Note, that it is a caller's responsibility to ensure that input parameters are valid and point to correct memory locations.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> ACL context to search with.
<br/>
<i>data</i> Array of pointers to input data buffers to perform search. Note that all fields in input data buffers supposed to be in network byte order (MSB).
<br/>
<i>results</i> Array of search results, <i>categories</i> results per each input data buffer.
<br/>
<i>num</i> Number of elements in the input data buffers array.
<br/>
<i>categories</i> Number of maximum possible matches for each input buffer, one possible match per category.
<br/>
<i>alg</i> Algorithm to be used for the search. It is the caller responsibility to ensure that the value refers to the existing algorithm, and that it could be run on the given CPU.</p>
<p><b>Returns</b></p>
<p>zero on successful completion. -EINVAL for incorrect arguments.</p> <h3>void rte_acl_dump (const struct rte_acl_ctx * ctx)</h3>
<p>Dump an ACL context structure to the console.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> ACL context to dump.</p> <h3>void rte_acl_list_dump (void )</h3>
<p>Dump all ACL context structures to the console.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
