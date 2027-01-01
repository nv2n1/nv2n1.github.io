---
title: "rte_crypto_sym_op_alloc_from_mbuf_priv_data(3)"
name: "rte_crypto_sym_op_alloc_from_mbuf_priv_data"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_sym_op_alloc_from_mbuf_priv_data/"
description: "rte_crypto.h"
---

<p>rte_crypto.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mbuf.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_mempool.h&gt;
#include &lt;rte_common.h&gt;
#include 'rte_crypto_sym.h'
#include 'rte_crypto_asym.h'</code></pre><h3>Data Structures</h3><p>struct rte_crypto_op struct rte_crypto_op_pool_private</p><h3>Macros</h3><pre><code>#define RTE_CRYPTO_OP_AUX_FLAGS_SESS_SOFT_EXPIRY (1 &lt;&lt; 0)
#define RTE_CRYPTO_OP_AUX_FLAGS_IPSEC_SOFT_EXPIRY RTE_CRYPTO_OP_AUX_FLAGS_SESS_SOFT_EXPIRY</code></pre><h3>Enumerations</h3><p>enum rte_crypto_op_type { RTE_CRYPTO_OP_TYPE_UNDEFINED, RTE_CRYPTO_OP_TYPE_SYMMETRIC, RTE_CRYPTO_OP_TYPE_ASYMMETRIC } enum rte_crypto_op_status { RTE_CRYPTO_OP_STATUS_SUCCESS, RTE_CRYPTO_OP_STATUS_NOT_PROCESSED, RTE_CRYPTO_OP_STATUS_AUTH_FAILED, RTE_CRYPTO_OP_STATUS_INVALID_SESSION, RTE_CRYPTO_OP_STATUS_INVALID_ARGS, RTE_CRYPTO_OP_STATUS_ERROR } enum rte_crypto_op_sess_type { RTE_CRYPTO_OP_WITH_SESSION, RTE_CRYPTO_OP_SESSIONLESS, RTE_CRYPTO_OP_SECURITY_SESSION }</p><h3>Functions</h3><pre><code>static void __rte_crypto_op_reset (struct rte_crypto_op *op, enum rte_crypto_op_type type)
static uint16_t __rte_crypto_op_get_priv_data_size (struct rte_mempool *mempool)
struct rte_mempool * rte_crypto_op_pool_create (const char *name, enum rte_crypto_op_type type, unsigned nb_elts, unsigned cache_size, uint16_t priv_size, int socket_id)
static int __rte_crypto_op_raw_bulk_alloc (struct rte_mempool *mempool, enum rte_crypto_op_type type, struct rte_crypto_op **ops, uint16_t nb_ops)
static struct rte_crypto_op * rte_crypto_op_alloc (struct rte_mempool *mempool, enum rte_crypto_op_type type)
static unsigned rte_crypto_op_bulk_alloc (struct rte_mempool *mempool, enum rte_crypto_op_type type, struct rte_crypto_op **ops, uint16_t nb_ops)
static void * __rte_crypto_op_get_priv_data (struct rte_crypto_op *op, uint32_t size)
static void rte_crypto_op_free (struct rte_crypto_op *op)
static struct rte_crypto_op * rte_crypto_sym_op_alloc_from_mbuf_priv_data (struct rte_mbuf *m)
static struct rte_crypto_sym_xform * rte_crypto_op_sym_xforms_alloc (struct rte_crypto_op *op, uint8_t nb_xforms)
static int rte_crypto_op_attach_sym_session (struct rte_crypto_op *op, void *sess)
static int rte_crypto_op_attach_asym_session (struct rte_crypto_op *op, struct rte_cryptodev_asym_session *sess)</code></pre><h2>Detailed Description</h2>
<p>RTE Cryptography Common Definitions</p>
<p>Definition in file <b>rte_crypto.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_CRYPTO_OP_AUX_FLAGS_SESS_SOFT_EXPIRY (1 &lt;&lt; 0)</h3>
<p>Session soft expiry limit has been reached. Applicable for any session that has a soft lifetime feature supported.</p>

<p><b>See also</b></p>
<p><b>rte_security_ipsec_lifetime</b></p>
<p><b>rte_security_tls_record_lifetime</b></p> <p>Definition at line <b>68</b> of file <b>rte_crypto.h</b>.</p> <h3>#define RTE_CRYPTO_OP_AUX_FLAGS_IPSEC_SOFT_EXPIRY <b>RTE_CRYPTO_OP_AUX_FLAGS_SESS_SOFT_EXPIRY</b></h3>
<p>SA soft expiry limit has been reached</p>
<p>Definition at line <b>78</b> of file <b>rte_crypto.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_crypto_op_type</b></h3>
<p>Crypto operation types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_OP_TYPE_UNDEFINED </i></b></dt> 
<dd>Undefined operation type</dd> 
<dt><b><i>RTE_CRYPTO_OP_TYPE_SYMMETRIC </i></b></dt> 
<dd>Symmetric operation</dd> 
<dt><b><i>RTE_CRYPTO_OP_TYPE_ASYMMETRIC </i></b></dt> 
<dd>Asymmetric operation</dd>
</dl>
<p>Definition at line <b>28</b> of file <b>rte_crypto.h</b>.</p> <h3>enum <b>rte_crypto_op_status</b></h3>
<p>Status of crypto operation</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_OP_STATUS_SUCCESS </i></b></dt> 
<dd>Operation completed successfully</dd> 
<dt><b><i>RTE_CRYPTO_OP_STATUS_NOT_PROCESSED </i></b></dt> 
<dd>Operation has not yet been processed by a crypto device</dd> 
<dt><b><i>RTE_CRYPTO_OP_STATUS_AUTH_FAILED </i></b></dt> 
<dd>Authentication verification failed</dd> 
<dt><b><i>RTE_CRYPTO_OP_STATUS_INVALID_SESSION </i></b></dt> 
<dd>Symmetric operation failed due to invalid session arguments, or if in session-less mode, failed to allocate private operation material.</dd> 
<dt><b><i>RTE_CRYPTO_OP_STATUS_INVALID_ARGS </i></b></dt> 
<dd>Operation failed due to invalid arguments in request</dd> 
<dt><b><i>RTE_CRYPTO_OP_STATUS_ERROR </i></b></dt> 
<dd>Error handling operation</dd>
</dl>
<p>Definition at line <b>38</b> of file <b>rte_crypto.h</b>.</p> <h3>enum <b>rte_crypto_op_sess_type</b></h3>
<p>Crypto operation session type. This is used to specify whether a crypto operation has session structure attached for immutable parameters or if all operation information is included in the operation data structure.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_OP_WITH_SESSION </i></b></dt> 
<dd>Session based crypto operation</dd> 
<dt><b><i>RTE_CRYPTO_OP_SESSIONLESS </i></b></dt> 
<dd>Session-less crypto operation</dd> 
<dt><b><i>RTE_CRYPTO_OP_SECURITY_SESSION </i></b></dt> 
<dd>Security session crypto operation</dd>
</dl>
<p>Definition at line <b>61</b> of file <b>rte_crypto.h</b>.</p> <h2>Function Documentation</h2> <h3>void __rte_crypto_op_reset (struct <b>rte_crypto_op</b> * op, enum <b>rte_crypto_op_type</b> type) [inline], [static]</h3>
<p>Reset the fields of a crypto operation to their default values.</p>

<p><b>Parameters</b></p>
<p><i>op</i> The crypto operation to be reset.
<br/>
<i>type</i> The crypto operation type.</p>
<p>Definition at line <b>196</b> of file <b>rte_crypto.h</b>.</p> <h3>uint16_t __rte_crypto_op_get_priv_data_size (struct <b>rte_mempool</b> * mempool) [inline], [static]</h3>
<p>Returns the size of private data allocated with each <b>rte_crypto_op</b> object by the mempool</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> <b>rte_crypto_op</b> mempool</p>
<p><b>Returns</b></p>
<p>private data size</p>
<p>Definition at line <b>235</b> of file <b>rte_crypto.h</b>.</p> <h3>struct <b>rte_mempool</b> * rte_crypto_op_pool_create (const char * name, enum <b>rte_crypto_op_type</b> type, unsigned nb_elts, unsigned cache_size, uint16_t priv_size, int socket_id)</h3>
<p>Creates a crypto operation pool</p>

<p><b>Parameters</b></p>
<p><i>name</i> pool name
<br/>
<i>type</i> crypto operation type, use RTE_CRYPTO_OP_TYPE_UNDEFINED for a pool which supports all operation types
<br/>
<i>nb_elts</i> number of elements in pool
<br/>
<i>cache_size</i> Number of elements to cache on lcore, see <i>rte_mempool_create</i> for further details about cache size
<br/>
<i>priv_size</i> Size of private data to allocate with each operation
<br/>
<i>socket_id</i> Socket to allocate memory on</p>
<p><b>Returns</b></p> <ul> <li>On success pointer to mempool</li> <li>On failure NULL</li>
</ul> <h3>int __rte_crypto_op_raw_bulk_alloc (struct <b>rte_mempool</b> * mempool, enum <b>rte_crypto_op_type</b> type, struct <b>rte_crypto_op</b> ** ops, uint16_t nb_ops) [inline], [static]</h3>
<p>Bulk allocate raw element from mempool and return as crypto operations</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> crypto operation mempool.
<br/>
<i>type</i> crypto operation type.
<br/>
<i>ops</i> Array to place allocated crypto operations
<br/>
<i>nb_ops</i> Number of crypto operations to allocate</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>On success returns number of ops allocated</dd>
</dl> <p>Definition at line <b>280</b> of file <b>rte_crypto.h</b>.</p> <h3>struct <b>rte_crypto_op</b> * rte_crypto_op_alloc (struct <b>rte_mempool</b> * mempool, enum <b>rte_crypto_op_type</b> type) [inline], [static]</h3>
<p>Allocate a crypto operation from a mempool with default parameters set</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> crypto operation mempool
<br/>
<i>type</i> operation type to allocate</p>
<p><b>Returns</b></p> <ul> <li>On success returns a valid <b>rte_crypto_op</b> structure</li> <li>On failure returns NULL</li>
</ul> <p>Definition at line <b>308</b> of file <b>rte_crypto.h</b>.</p> <h3>unsigned rte_crypto_op_bulk_alloc (struct <b>rte_mempool</b> * mempool, enum <b>rte_crypto_op_type</b> type, struct <b>rte_crypto_op</b> ** ops, uint16_t nb_ops) [inline], [static]</h3>
<p>Bulk allocate crypto operations from a mempool with default parameters set</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> crypto operation mempool
<br/>
<i>type</i> operation type to allocate
<br/>
<i>ops</i> Array to place allocated crypto operations
<br/>
<i>nb_ops</i> Number of crypto operations to allocate</p>
<p><b>Returns</b></p> <ul> <li>nb_ops if the number of operations requested were allocated.</li> <li>0 if the requested number of ops are not available. None are allocated in this case.</li>
</ul> <p>Definition at line <b>338</b> of file <b>rte_crypto.h</b>.</p> <h3>void * __rte_crypto_op_get_priv_data (struct <b>rte_crypto_op</b> * op, uint32_t size) [inline], [static]</h3>
<p>Returns a pointer to the private data of a crypto operation if that operation has enough capacity for requested size.</p>

<p><b>Parameters</b></p>
<p><i>op</i> crypto operation.
<br/>
<i>size</i> size of space requested in private data.</p>
<p><b>Returns</b></p> <ul> <li>if sufficient space available returns pointer to start of private data</li> <li>if insufficient space returns NULL</li>
</ul> <p>Definition at line <b>368</b> of file <b>rte_crypto.h</b>.</p> <h3>void rte_crypto_op_free (struct <b>rte_crypto_op</b> * op) [inline], [static]</h3>
<p>free crypto operation structure If operation has been allocate from a <b>rte_mempool</b>, then the operation will be returned to the mempool.</p>

<p><b>Parameters</b></p>
<p><i>op</i> Pointer to symmetric crypto operation allocated with <b>rte_crypto_op_alloc()</b> If op is NULL, no operation is performed.</p>
<p>Definition at line <b>398</b> of file <b>rte_crypto.h</b>.</p> <h3>struct <b>rte_crypto_op</b> * rte_crypto_sym_op_alloc_from_mbuf_priv_data (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Allocate a symmetric crypto operation in the private data of an mbuf.</p>

<p><b>Parameters</b></p>
<p><i>m</i> mbuf which is associated with the crypto operation, the operation will be allocated in the private data of that mbuf.</p>
<p><b>Returns</b></p> <ul> <li>On success returns a pointer to the crypto operation.</li> <li>On failure returns NULL.</li>
</ul> <p>Definition at line <b>416</b> of file <b>rte_crypto.h</b>.</p> <h3>struct <b>rte_crypto_sym_xform</b> * rte_crypto_op_sym_xforms_alloc (struct <b>rte_crypto_op</b> * op, uint8_t nb_xforms) [inline], [static]</h3>
<p>Allocate space for symmetric crypto xforms in the private data space of the crypto operation. This also defaults the crypto xform type and configures the chaining of the xforms in the crypto operation</p>

<p><b>Returns</b></p> <ul> <li>On success returns pointer to first crypto xform in crypto operations chain</li> <li>On failure returns NULL</li>
</ul> <p>Definition at line <b>450</b> of file <b>rte_crypto.h</b>.</p> <h3>int rte_crypto_op_attach_sym_session (struct <b>rte_crypto_op</b> * op, void * sess) [inline], [static]</h3>
<p>Attach a session to a crypto operation</p>

<p><b>Parameters</b></p>
<p><i>op</i> crypto operation, must be of type symmetric
<br/>
<i>sess</i> cryptodev session</p>
<p>Definition at line <b>476</b> of file <b>rte_crypto.h</b>.</p> <h3>int rte_crypto_op_attach_asym_session (struct <b>rte_crypto_op</b> * op, struct rte_cryptodev_asym_session * sess) [inline], [static]</h3>
<p>Attach a asymmetric session to a crypto operation</p>

<p><b>Parameters</b></p>
<p><i>op</i> crypto operation, must be of type asymmetric
<br/>
<i>sess</i> cryptodev session</p>
<p>Definition at line <b>493</b> of file <b>rte_crypto.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
