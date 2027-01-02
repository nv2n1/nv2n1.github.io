---
title: "rte_mempool(3)"
name: "rte_mempool"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mempool/"
description: "rte_mempool"
---

<p>rte_mempool</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_MEMPOOL_NAMESIZE] void * pool_config const struct rte_memzone * mz unsigned int flags int socket_id uint32_t size uint32_t cache_size uint32_t elt_size uint32_t header_size uint32_t trailer_size unsigned private_data_size int32_t ops_index struct rte_mempool_cache * local_cache uint32_t populated_size struct rte_mempool_objhdr_list elt_list uint32_t nb_mem_chunks struct rte_mempool_memhdr_list mem_list</p><h2>Detailed Description</h2>
<p>The RTE mempool structure.</p>
<p>Definition at line <b>230</b> of file <b>rte_mempool.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[RTE_MEMPOOL_NAMESIZE]</h3>
<p>Name of mempool.</p>
<p>Definition at line <b>231</b> of file <b>rte_mempool.h</b>.</p> <h3>void* pool_data</h3>
<p>Ring or pool to store objects.</p>
<p>Definition at line <b>233</b> of file <b>rte_mempool.h</b>.</p> <h3>uint64_t pool_id</h3>
<p>External mempool identifier.</p>
<p>Definition at line <b>234</b> of file <b>rte_mempool.h</b>.</p> <h3>void* pool_config</h3>
<p>optional args for ops alloc.</p>
<p>Definition at line <b>236</b> of file <b>rte_mempool.h</b>.</p> <h3>const struct <b>rte_memzone</b>* mz</h3>
<p>Memzone where pool is alloc'd.</p>
<p>Definition at line <b>237</b> of file <b>rte_mempool.h</b>.</p> <h3>unsigned int flags</h3>
<p>Flags of the mempool.</p>
<p>Definition at line <b>238</b> of file <b>rte_mempool.h</b>.</p> <h3>int socket_id</h3>
<p>Socket id passed at create.</p>
<p>Definition at line <b>239</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t size</h3>
<p>Max size of the mempool.</p>
<p>Definition at line <b>240</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t cache_size</h3>
<p>Size of per-lcore default local cache.</p>
<p>Definition at line <b>241</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t elt_size</h3>
<p>Size of an element.</p>
<p>Definition at line <b>244</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t header_size</h3>
<p>Size of header (before elt).</p>
<p>Definition at line <b>245</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t trailer_size</h3>
<p>Size of trailer (after elt).</p>
<p>Definition at line <b>246</b> of file <b>rte_mempool.h</b>.</p> <h3>unsigned private_data_size</h3>
<p>Size of private data.</p>
<p>Definition at line <b>248</b> of file <b>rte_mempool.h</b>.</p> <h3>int32_t ops_index</h3>
<p>Index into <b>rte_mempool_ops_table</b> array of mempool ops structs, which contain callback function pointers. We're using an index here rather than pointers to the callbacks to facilitate any secondary processes that may want to use this mempool.</p>
<p>Definition at line <b>256</b> of file <b>rte_mempool.h</b>.</p> <h3>struct <b>rte_mempool_cache</b>* local_cache</h3>
<p>Per-lcore local cache</p>
<p>Definition at line <b>258</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t populated_size</h3>
<p>Number of populated objects.</p>
<p>Definition at line <b>260</b> of file <b>rte_mempool.h</b>.</p> <h3>struct rte_mempool_objhdr_list elt_list</h3>
<p>List of objects in pool</p>
<p>Definition at line <b>261</b> of file <b>rte_mempool.h</b>.</p> <h3>uint32_t nb_mem_chunks</h3>
<p>Number of memory chunks</p>
<p>Definition at line <b>262</b> of file <b>rte_mempool.h</b>.</p> <h3>struct rte_mempool_memhdr_list mem_list</h3>
<p>List of memory chunks</p>
<p>Definition at line <b>263</b> of file <b>rte_mempool.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
