---
title: "RTE_COMP_OP_STATUS_CHECKSUM_VALIDATION_FAILED(3)"
name: "rte_comp_op_status_checksum_validation_failed"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_comp_op_status_checksum_validation_failed/"
description: "rte_comp.h"
---

<p>rte_comp.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_mbuf.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_comp_deflate_params struct rte_comp_inflate_params struct rte_comp_lz4_params struct rte_comp_compress_xform struct rte_comp_decompress_xform struct rte_comp_xform struct rte_comp_op</p><h3>Macros</h3><pre><code>#define RTE_COMP_FF_STATEFUL_COMPRESSION (1ULL &lt;&lt; 0)
#define RTE_COMP_FF_STATEFUL_DECOMPRESSION (1ULL &lt;&lt; 1)
#define RTE_COMP_FF_OOP_SGL_IN_SGL_OUT (1ULL &lt;&lt; 2)
#define RTE_COMP_FF_OOP_SGL_IN_LB_OUT (1ULL &lt;&lt; 3)
#define RTE_COMP_FF_OOP_LB_IN_SGL_OUT (1ULL &lt;&lt; 4)
#define RTE_COMP_FF_ADLER32_CHECKSUM (1ULL &lt;&lt; 5)
#define RTE_COMP_FF_CRC32_CHECKSUM (1ULL &lt;&lt; 6)
#define RTE_COMP_FF_CRC32_ADLER32_CHECKSUM (1ULL &lt;&lt; 7)
#define RTE_COMP_FF_MULTI_PKT_CHECKSUM (1ULL &lt;&lt; 8)
#define RTE_COMP_FF_SHA1_HASH (1ULL &lt;&lt; 9)
#define RTE_COMP_FF_SHA2_SHA256_HASH (1ULL &lt;&lt; 10)
#define RTE_COMP_FF_NONCOMPRESSED_BLOCKS (1ULL &lt;&lt; 11)
#define RTE_COMP_FF_SHAREABLE_PRIV_XFORM (1ULL &lt;&lt; 12)
#define RTE_COMP_FF_HUFFMAN_FIXED (1ULL &lt;&lt; 13)
#define RTE_COMP_FF_HUFFMAN_DYNAMIC (1ULL &lt;&lt; 14)
#define RTE_COMP_FF_XXHASH32_CHECKSUM (1ULL &lt;&lt; 15)
#define RTE_COMP_FF_LZ4_DICT_ID (1ULL &lt;&lt; 16)
#define RTE_COMP_FF_LZ4_CONTENT_WITH_CHECKSUM (1ULL &lt;&lt; 17)
#define RTE_COMP_FF_LZ4_CONTENT_SIZE (1ULL &lt;&lt; 18)
#define RTE_COMP_FF_LZ4_BLOCK_INDEPENDENCE (1ULL &lt;&lt; 19)
#define RTE_COMP_FF_LZ4_BLOCK_WITH_CHECKSUM (1ULL &lt;&lt; 20)
#define RTE_COMP_LEVEL_NONE (0)
#define RTE_COMP_LEVEL_MIN (1)
#define RTE_COMP_LEVEL_MAX (9)
#define RTE_COMP_LZ4_FLAG_DICT_ID (1 &lt;&lt; 0)
#define RTE_COMP_LZ4_FLAG_CONTENT_CHECKSUM (1 &lt;&lt; 2)
#define RTE_COMP_LZ4_FLAG_CONTENT_SIZE (1 &lt;&lt; 3)
#define RTE_COMP_LZ4_FLAG_BLOCK_CHECKSUM (1 &lt;&lt; 4)
#define RTE_COMP_LZ4_FLAG_BLOCK_INDEPENDENCE (1 &lt;&lt; 5)</code></pre><h3>Enumerations</h3><p>enum rte_comp_op_status { RTE_COMP_OP_STATUS_SUCCESS = 0, RTE_COMP_OP_STATUS_NOT_PROCESSED, RTE_COMP_OP_STATUS_INVALID_ARGS, RTE_COMP_OP_STATUS_ERROR, RTE_COMP_OP_STATUS_INVALID_STATE, RTE_COMP_OP_STATUS_OUT_OF_SPACE_TERMINATED, RTE_COMP_OP_STATUS_OUT_OF_SPACE_RECOVERABLE, RTE_COMP_OP_STATUS_CHECKSUM_VALIDATION_FAILED } enum rte_comp_algorithm { } enum rte_comp_hash_algorithm { RTE_COMP_HASH_ALGO_NONE = 0, RTE_COMP_HASH_ALGO_SHA1, RTE_COMP_HASH_ALGO_SHA2_256 } enum rte_comp_checksum_type { RTE_COMP_CHECKSUM_NONE, RTE_COMP_CHECKSUM_CRC32, RTE_COMP_CHECKSUM_ADLER32, RTE_COMP_CHECKSUM_CRC32_ADLER32, RTE_COMP_CHECKSUM_XXHASH32, RTE_COMP_CHECKSUM_3GPP_PDCP_UDC } enum rte_comp_huffman { RTE_COMP_HUFFMAN_DEFAULT, RTE_COMP_HUFFMAN_FIXED, RTE_COMP_HUFFMAN_DYNAMIC } enum rte_comp_flush_flag { RTE_COMP_FLUSH_NONE, RTE_COMP_FLUSH_SYNC, RTE_COMP_FLUSH_FULL, RTE_COMP_FLUSH_FINAL } enum rte_comp_xform_type { RTE_COMP_COMPRESS, RTE_COMP_DECOMPRESS } enum rte_comp_op_type { RTE_COMP_OP_STATELESS, RTE_COMP_OP_STATEFUL }</p><h3>Functions</h3><pre><code>void rte_comp_op_free (struct rte_comp_op *op)
struct rte_mempool * rte_comp_op_pool_create (const char *name, unsigned int nb_elts, unsigned int cache_size, uint16_t user_size, int socket_id) __rte_malloc __rte_dealloc(rte_comp_op_free
struct rte_mempool struct rte_comp_op * rte_comp_op_alloc (struct rte_mempool *mempool)
int rte_comp_op_bulk_alloc (struct rte_mempool *mempool, struct rte_comp_op **ops, uint16_t nb_ops)
void rte_comp_op_bulk_free (struct rte_comp_op **ops, uint16_t nb_ops)
const char * rte_comp_get_feature_name (uint64_t flag)</code></pre><h2>Detailed Description</h2>
<p>RTE definitions for Data Compression Service</p>
<p>Definition in file <b>rte_comp.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_COMP_FF_STATEFUL_COMPRESSION (1ULL &lt;&lt; 0)</h3>
<p>compression service feature flags</p>

<p><b>Note</b></p>
<p>New features flags should be added to the end of the list</p>
<p>Keep these flags synchronised with <b>rte_comp_get_feature_name()</b> Stateful compression is supported</p>
<p>Definition at line <b>28</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_STATEFUL_DECOMPRESSION (1ULL &lt;&lt; 1)</h3>
<p>Stateful decompression is supported</p>
<p>Definition at line <b>30</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_OOP_SGL_IN_SGL_OUT (1ULL &lt;&lt; 2)</h3>
<p>Out-of-place Scatter-gather (SGL) buffers, with multiple segments, are supported in input and output</p>
<p>Definition at line <b>32</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_OOP_SGL_IN_LB_OUT (1ULL &lt;&lt; 3)</h3>
<p>Out-of-place Scatter-gather (SGL) buffers are supported in input, combined with linear buffers (LB), with a single segment, in output</p>
<p>Definition at line <b>36</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_OOP_LB_IN_SGL_OUT (1ULL &lt;&lt; 4)</h3>
<p>Out-of-place Scatter-gather (SGL) buffers are supported in output, combined with linear buffers (LB) in input</p>
<p>Definition at line <b>41</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_ADLER32_CHECKSUM (1ULL &lt;&lt; 5)</h3>
<p>Adler-32 Checksum is supported</p>
<p>Definition at line <b>45</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_CRC32_CHECKSUM (1ULL &lt;&lt; 6)</h3>
<p>CRC32 Checksum is supported</p>
<p>Definition at line <b>47</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_CRC32_ADLER32_CHECKSUM (1ULL &lt;&lt; 7)</h3>
<p>Adler-32/CRC32 Checksum is supported</p>
<p>Definition at line <b>49</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_MULTI_PKT_CHECKSUM (1ULL &lt;&lt; 8)</h3>
<p>Generation of checksum across multiple stateless packets is supported</p>
<p>Definition at line <b>51</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_SHA1_HASH (1ULL &lt;&lt; 9)</h3>
<p>SHA1 Hash is supported</p>
<p>Definition at line <b>53</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_SHA2_SHA256_HASH (1ULL &lt;&lt; 10)</h3>
<p>SHA256 Hash of SHA2 family is supported</p>
<p>Definition at line <b>55</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_NONCOMPRESSED_BLOCKS (1ULL &lt;&lt; 11)</h3>
<p>Creation of non-compressed blocks using RTE_COMP_LEVEL_NONE is supported</p>
<p>Definition at line <b>57</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_SHAREABLE_PRIV_XFORM (1ULL &lt;&lt; 12)</h3>
<p>Private xforms created by the PMD can be shared across multiple stateless operations. If not set, then app needs to create as many priv_xforms as it expects to have stateless operations in-flight.</p>
<p>Definition at line <b>59</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_HUFFMAN_FIXED (1ULL &lt;&lt; 13)</h3>
<p>Fixed huffman encoding is supported</p>
<p>Definition at line <b>65</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_HUFFMAN_DYNAMIC (1ULL &lt;&lt; 14)</h3>
<p>Dynamic huffman encoding is supported</p>
<p>Definition at line <b>67</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_XXHASH32_CHECKSUM (1ULL &lt;&lt; 15)</h3>
<p>xxHash-32 Checksum is supported</p>
<p>Definition at line <b>69</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_LZ4_DICT_ID (1ULL &lt;&lt; 16)</h3>
<p>LZ4 dictionary ID is supported</p>
<p>Definition at line <b>71</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_LZ4_CONTENT_WITH_CHECKSUM (1ULL &lt;&lt; 17)</h3>
<p>LZ4 content with checksum is supported</p>
<p>Definition at line <b>73</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_LZ4_CONTENT_SIZE (1ULL &lt;&lt; 18)</h3>
<p>LZ4 content size is supported</p>
<p>Definition at line <b>75</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_LZ4_BLOCK_INDEPENDENCE (1ULL &lt;&lt; 19)</h3>
<p>LZ4 block independent is supported</p>
<p>Definition at line <b>77</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_FF_LZ4_BLOCK_WITH_CHECKSUM (1ULL &lt;&lt; 20)</h3>
<p>LZ4 block with checksum is supported</p>
<p>Definition at line <b>79</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_LEVEL_NONE (0)</h3>
<p>Use PMD Default</p>
<p>Definition at line <b>150</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_LEVEL_MIN (1)</h3>
<p>Output uncompressed blocks if supported by the specified algorithm</p>
<p>Definition at line <b>152</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_LEVEL_MAX (9)</h3>
<p>Use minimum compression level supported by the PMD</p>
<p>Definition at line <b>154</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_LZ4_FLAG_DICT_ID (1 &lt;&lt; 0)</h3>
<p>Dictionary ID flag If this flag is set, a 4-byte dict-ID field will be present, after the descriptor flags and the content size.</p>
<p>Definition at line <b>258</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_LZ4_FLAG_CONTENT_CHECKSUM (1 &lt;&lt; 2)</h3>
<p>Content checksum flag If this flag is set, a 32-bit content checksum will be appended after the end mark.</p>
<p>Definition at line <b>265</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_LZ4_FLAG_CONTENT_SIZE (1 &lt;&lt; 3)</h3>
<p>Content size flag If this flag is set, the uncompressed size of data included within the frame will be present as an 8-byte unsigned little-endian value, after the flags. Content size usage is optional.</p>
<p>Definition at line <b>273</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_LZ4_FLAG_BLOCK_CHECKSUM (1 &lt;&lt; 4)</h3>
<p>Block checksum flag. If this flag is set, each data block will be followed by a 4-byte checksum, calculated with the xxHash-32 algorithm on the raw (compressed) data block. The intent is to detect data corruption (storage or transmission errors) immediately, before decoding. Block checksum usage is optional.</p>
<p>Definition at line <b>283</b> of file <b>rte_comp.h</b>.</p> <h3>#define RTE_COMP_LZ4_FLAG_BLOCK_INDEPENDENCE (1 &lt;&lt; 5)</h3>
<p>Block independence flag. If this flag is set to 1, blocks are independent. If this flag is set to 0, each block depends on previous ones (up to LZ4 window size, which is 64 KB). In such case, it is necessary to decode all blocks in sequence. Block dependency improves compression ratio, especially for small blocks. On the other hand, it makes random access or multi-threaded decoding impossible.</p>
<p>Definition at line <b>294</b> of file <b>rte_comp.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_comp_op_status</b></h3>
<p>Status of comp operation</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COMP_OP_STATUS_SUCCESS </i></b></dt> 
<dd>Operation completed successfully</dd> 
<dt><b><i>RTE_COMP_OP_STATUS_NOT_PROCESSED </i></b></dt> 
<dd>Operation has not yet been processed by the device</dd> 
<dt><b><i>RTE_COMP_OP_STATUS_INVALID_ARGS </i></b></dt> 
<dd>Operation failed due to invalid arguments in request</dd> 
<dt><b><i>RTE_COMP_OP_STATUS_ERROR </i></b></dt> 
<dd>Error handling operation</dd> 
<dt><b><i>RTE_COMP_OP_STATUS_INVALID_STATE </i></b></dt> 
<dd>Operation is invoked in invalid state</dd> 
<dt><b><i>RTE_COMP_OP_STATUS_OUT_OF_SPACE_TERMINATED </i></b></dt> 
<dd>Output buffer ran out of space before operation completed. Error case. Application must resubmit all data with a larger output buffer.</dd> 
<dt><b><i>RTE_COMP_OP_STATUS_OUT_OF_SPACE_RECOVERABLE </i></b></dt> 
<dd>Output buffer ran out of space before operation completed, but this is not an error case. Output data up to op.produced can be used and next op in the stream should continue on from op.consumed+1.</dd> 
<dt><b><i>RTE_COMP_OP_STATUS_CHECKSUM_VALIDATION_FAILED </i></b></dt> 
<dd>Checksum validation failed. Either calculated does checksum not match the one provided or there was an error calculating the checksum</dd>
</dl>
<p>Definition at line <b>83</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_algorithm</b></h3>
<p>Compression Algorithms</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COMP_ALGO_NULL </i></b></dt> 
<dd>No Compression algorithm No compression. Pass-through, data is copied unchanged from source buffer to destination buffer.</dd> 
<dt><b><i>RTE_COMP_ALGO_DEFLATE </i></b></dt> 
<dd>DEFLATE compression algorithm https://tools.ietf.org/html/rfc1951</dd> 
<dt><b><i>RTE_COMP_ALGO_LZS </i></b></dt> 
<dd>LZS compression algorithm https://tools.ietf.org/html/rfc2395</dd> 
<dt><b><i>RTE_COMP_ALGO_LZ4 </i></b></dt> 
<dd>LZ4 compression algorithm https://github.com/lz4/lz4</dd>
</dl>
<p>Definition at line <b>111</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_hash_algorithm</b></h3>
<p>Compression Hash Algorithms</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COMP_HASH_ALGO_NONE </i></b></dt> 
<dd>No hash</dd> 
<dt><b><i>RTE_COMP_HASH_ALGO_SHA1 </i></b></dt> 
<dd>SHA1 hash algorithm</dd> 
<dt><b><i>RTE_COMP_HASH_ALGO_SHA2_256 </i></b></dt> 
<dd>SHA256 hash algorithm of SHA2 family</dd>
</dl>
<p>Definition at line <b>134</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_checksum_type</b></h3>
<p>Use maximum compression level supported by the PMD Compression checksum types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COMP_CHECKSUM_NONE </i></b></dt> 
<dd>No checksum generated</dd> 
<dt><b><i>RTE_COMP_CHECKSUM_CRC32 </i></b></dt> 
<dd>Generates a CRC32 checksum, as used by gzip</dd> 
<dt><b><i>RTE_COMP_CHECKSUM_ADLER32 </i></b></dt> 
<dd>Generates an Adler-32 checksum, as used by zlib</dd> 
<dt><b><i>RTE_COMP_CHECKSUM_CRC32_ADLER32 </i></b></dt> 
<dd>Generates both Adler-32 and CRC32 checksums, concatenated. CRC32 is in the lower 32bits, Adler-32 in the upper 32 bits.</dd> 
<dt><b><i>RTE_COMP_CHECKSUM_XXHASH32 </i></b></dt> 
<dd>Generates a xxHash-32 checksum, as used by LZ4. https://github.com/Cyan4973/xxHash/blob/dev/doc/xxhash_spec.md</dd> 
<dt><b><i>RTE_COMP_CHECKSUM_3GPP_PDCP_UDC </i></b></dt> 
<dd>Generates checksum as defined under Uplink Data Compression checksum as defined in the 3GPP PDCP specification</dd>
</dl>
<p>Definition at line <b>158</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_huffman</b></h3>
<p>Compression Huffman Type - used by DEFLATE algorithm</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COMP_HUFFMAN_DEFAULT </i></b></dt> 
<dd>PMD may choose which Huffman codes to use</dd> 
<dt><b><i>RTE_COMP_HUFFMAN_FIXED </i></b></dt> 
<dd>Use Fixed Huffman codes</dd> 
<dt><b><i>RTE_COMP_HUFFMAN_DYNAMIC </i></b></dt> 
<dd>Use Dynamic Huffman codes</dd>
</dl>
<p>Definition at line <b>180</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_flush_flag</b></h3>
<p>Compression flush flags</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COMP_FLUSH_NONE </i></b></dt> 
<dd>Data is not flushed. Output may remain in the compressor and be processed during a following op. It may not be possible to decompress output until a later op with some other flush flag has been sent.</dd> 
<dt><b><i>RTE_COMP_FLUSH_SYNC </i></b></dt> 
<dd>All data should be flushed to output buffer. Output data can be decompressed. However state and history is not cleared, so future operations may use history from this operation.</dd> 
<dt><b><i>RTE_COMP_FLUSH_FULL </i></b></dt> 
<dd>All data should be flushed to output buffer. Output data can be decompressed. State and history data is cleared, so future ops will be independent of ops processed before this.</dd> 
<dt><b><i>RTE_COMP_FLUSH_FINAL </i></b></dt> 
<dd>Same as RTE_COMP_FLUSH_FULL but if op.algo is RTE_COMP_ALGO_DEFLATE then bfinal bit is set in the last block.</dd>
</dl>
<p>Definition at line <b>190</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_xform_type</b></h3>
<p>Compression transform types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COMP_COMPRESS </i></b></dt> 
<dd>Compression service - compress</dd> 
<dt><b><i>RTE_COMP_DECOMPRESS </i></b></dt> 
<dd>Compression service - decompress</dd>
</dl>
<p>Definition at line <b>213</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_op_type</b></h3>
<p>Compression operation type</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COMP_OP_STATELESS </i></b></dt> 
<dd>All data to be processed is submitted in the op, no state or history from previous ops is used and none will be stored for future ops. Flush flag must be set to either FLUSH_FULL or FLUSH_FINAL.</dd> 
<dt><b><i>RTE_COMP_OP_STATEFUL </i></b></dt> 
<dd>There may be more data to be processed after this op, it's part of a stream of data. State and history from previous ops can be used and resulting state and history can be stored for future ops, depending on flush flag.</dd>
</dl>
<p>Definition at line <b>221</b> of file <b>rte_comp.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_comp_op_free (struct <b>rte_comp_op</b> * op)</h3>
<p>Free operation structure If operation has been allocate from a <b>rte_mempool</b>, then the operation will be returned to the mempool.</p>

<p><b>Parameters</b></p>
<p><i>op</i> Compress operation pointer allocated from <b>rte_comp_op_alloc()</b> If op is NULL, no operation is performed.</p> <h3>struct <b>rte_mempool</b> * rte_comp_op_pool_create (const char * name, unsigned int nb_elts, unsigned int cache_size, uint16_t user_size, int socket_id)</h3>
<p>Creates an operation pool</p>

<p><b>Parameters</b></p>
<p><i>name</i> Compress pool name
<br/>
<i>nb_elts</i> Number of elements in pool
<br/>
<i>cache_size</i> Number of elements to cache on lcore, see <i>rte_mempool_create</i> for further details about cache size
<br/>
<i>user_size</i> Size of private data to allocate for user with each operation
<br/>
<i>socket_id</i> Socket to identifier allocate memory on</p>
<p><b>Returns</b></p> <ul> <li>On success pointer to mempool</li> <li>On failure NULL</li>
</ul> <h3>struct <b>rte_mempool</b> struct <b>rte_comp_op</b> * rte_comp_op_alloc (struct <b>rte_mempool</b> * mempool)</h3>
<p>Allocate an operation from a mempool with default parameters set</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> Compress operation mempool</p>
<p><b>Returns</b></p> <ul> <li>On success returns a valid <b>rte_comp_op</b> structure</li> <li>On failure returns NULL</li>
</ul> <h3>int rte_comp_op_bulk_alloc (struct <b>rte_mempool</b> * mempool, struct <b>rte_comp_op</b> ** ops, uint16_t nb_ops)</h3>
<p>Bulk allocate operations from a mempool with default parameters set</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> Compress operation mempool
<br/>
<i>ops</i> Array to place allocated operations
<br/>
<i>nb_ops</i> Number of operations to allocate</p>
<p><b>Returns</b></p> <ul> <li>nb_ops: Success, the nb_ops requested was allocated</li> <li>0: Not enough entries in the mempool; no ops are retrieved.</li>
</ul> <h3>void rte_comp_op_bulk_free (struct <b>rte_comp_op</b> ** ops, uint16_t nb_ops)</h3>
<p>Bulk free operation structures If operations have been allocated from an <b>rte_mempool</b>, then the operations will be returned to the mempool. The array entry will be cleared.</p>

<p><b>Parameters</b></p>
<p><i>ops</i> Array of Compress operations
<br/>
<i>nb_ops</i> Number of operations to free</p> <h3>const char * rte_comp_get_feature_name (uint64_t flag)</h3>
<p>Get the name of a compress service feature flag</p>

<p><b>Parameters</b></p>
<p><i>flag</i> The mask describing the flag</p>
<p><b>Returns</b></p>
<p>The name of this flag, or NULL if it's not a valid feature flag.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
