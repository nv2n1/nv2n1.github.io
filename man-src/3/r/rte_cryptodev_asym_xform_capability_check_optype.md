---
title: "rte_cryptodev_asym_xform_capability_check_optype(3)"
name: "rte_cryptodev_asym_xform_capability_check_optype"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_asym_xform_capability_check_optype/"
description: "rte_cryptodev.h"
---

<p>rte_cryptodev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include 'rte_kvargs.h'
#include 'rte_crypto.h'
#include &lt;rte_common.h&gt;
#include &lt;rte_rcu_qsbr.h&gt;
#include 'rte_cryptodev_trace_fp.h'
#include 'rte_cryptodev_core.h'</code></pre><h3>Data Structures</h3><p>struct rte_crypto_param_range struct rte_cryptodev_symmetric_capability struct rte_cryptodev_asymmetric_xform_capability struct rte_cryptodev_asymmetric_capability struct rte_cryptodev_capabilities struct rte_cryptodev_sym_capability_idx struct rte_cryptodev_asym_capability_idx struct rte_cryptodev_info struct rte_cryptodev_qp_conf struct rte_cryptodev_stats struct rte_cryptodev_config struct rte_cryptodev_cb union rte_cryptodev_session_ctx struct rte_crypto_raw_dp_ctx</p><h3>Macros</h3><pre><code>#define rte_crypto_op_ctod_offset(c, t, o)
#define rte_crypto_op_ctophys_offset(c, o)
#define RTE_CRYPTO_CIPHER_DATA_UNIT_LEN_512_BYTES RTE_BIT32(0)
#define RTE_CRYPTODEV_END_OF_CAPABILITIES_LIST()
#define RTE_CRYPTODEV_FF_SYMMETRIC_CRYPTO (1ULL &lt;&lt; 0)
#define RTE_CRYPTODEV_FF_ASYMMETRIC_CRYPTO (1ULL &lt;&lt; 1)
#define RTE_CRYPTODEV_FF_SYM_OPERATION_CHAINING (1ULL &lt;&lt; 2)
#define RTE_CRYPTODEV_FF_CPU_SSE (1ULL &lt;&lt; 3)
#define RTE_CRYPTODEV_FF_CPU_AVX (1ULL &lt;&lt; 4)
#define RTE_CRYPTODEV_FF_CPU_AVX2 (1ULL &lt;&lt; 5)
#define RTE_CRYPTODEV_FF_CPU_AESNI (1ULL &lt;&lt; 6)
#define RTE_CRYPTODEV_FF_HW_ACCELERATED (1ULL &lt;&lt; 7)
#define RTE_CRYPTODEV_FF_CPU_AVX512 (1ULL &lt;&lt; 8)
#define RTE_CRYPTODEV_FF_IN_PLACE_SGL (1ULL &lt;&lt; 9)
#define RTE_CRYPTODEV_FF_OOP_SGL_IN_SGL_OUT (1ULL &lt;&lt; 10)
#define RTE_CRYPTODEV_FF_OOP_SGL_IN_LB_OUT (1ULL &lt;&lt; 11)
#define RTE_CRYPTODEV_FF_OOP_LB_IN_SGL_OUT (1ULL &lt;&lt; 12)
#define RTE_CRYPTODEV_FF_OOP_LB_IN_LB_OUT (1ULL &lt;&lt; 13)
#define RTE_CRYPTODEV_FF_CPU_NEON (1ULL &lt;&lt; 14)
#define RTE_CRYPTODEV_FF_CPU_ARM_CE (1ULL &lt;&lt; 15)
#define RTE_CRYPTODEV_FF_SECURITY (1ULL &lt;&lt; 16)
#define RTE_CRYPTODEV_FF_RSA_PRIV_OP_KEY_EXP (1ULL &lt;&lt; 17)
#define RTE_CRYPTODEV_FF_RSA_PRIV_OP_KEY_QT (1ULL &lt;&lt; 18)
#define RTE_CRYPTODEV_FF_DIGEST_ENCRYPTED (1ULL &lt;&lt; 19)
#define RTE_CRYPTODEV_FF_ASYM_SESSIONLESS (1ULL &lt;&lt; 20)
#define RTE_CRYPTODEV_FF_SYM_CPU_CRYPTO (1ULL &lt;&lt; 21)
#define RTE_CRYPTODEV_FF_SYM_SESSIONLESS (1ULL &lt;&lt; 22)
#define RTE_CRYPTODEV_FF_NON_BYTE_ALIGNED_DATA (1ULL &lt;&lt; 23)
#define RTE_CRYPTODEV_FF_SYM_RAW_DP (1ULL &lt;&lt; 24)
#define RTE_CRYPTODEV_FF_CIPHER_MULTIPLE_DATA_UNITS (1ULL &lt;&lt; 25)
#define RTE_CRYPTODEV_FF_CIPHER_WRAPPED_KEY (1ULL &lt;&lt; 26)
#define RTE_CRYPTODEV_FF_SECURITY_INNER_CSUM (1ULL &lt;&lt; 27)
#define RTE_CRYPTODEV_FF_SECURITY_RX_INJECT (1ULL &lt;&lt; 28)
#define RTE_CRYPTODEV_FF_MLDSA_SIGN_PREHASH (1ULL &lt;&lt; 29)
#define RTE_CRYPTODEV_QP_PRIORITY_HIGHEST 0
#define RTE_CRYPTODEV_QP_PRIORITY_NORMAL 128
#define RTE_CRYPTODEV_QP_PRIORITY_LOWEST 255
#define RTE_CRYPTODEV_NAME_MAX_LEN (64)</code></pre><h3>Typedefs</h3><pre><code>typedef uint16_t(* rte_cryptodev_callback_fn) (uint16_t dev_id, uint16_t qp_id, struct rte_crypto_op **ops, uint16_t nb_ops, void *user_param)
typedef void(* rte_cryptodev_cb_fn) (uint8_t dev_id, enum rte_cryptodev_event_type event, void *cb_arg)
typedef uint32_t(* cryptodev_sym_raw_enqueue_burst_t) (void *qp, uint8_t *drv_ctx, struct rte_crypto_sym_vec *vec, union rte_crypto_sym_ofs ofs, void *user_data[], int *enqueue_status)
typedef int(* cryptodev_sym_raw_enqueue_t) (void *qp, uint8_t *drv_ctx, struct rte_crypto_vec *data_vec, uint16_t n_data_vecs, union rte_crypto_sym_ofs ofs, struct rte_crypto_va_iova_ptr *iv, struct rte_crypto_va_iova_ptr *digest, struct rte_crypto_va_iova_ptr *aad_or_auth_iv, void *user_data)
typedef int(* cryptodev_sym_raw_operation_done_t) (void *qp, uint8_t *drv_ctx, uint32_t n)
typedef uint32_t(* rte_cryptodev_raw_get_dequeue_count_t) (void *user_data)
typedef void(* rte_cryptodev_raw_post_dequeue_t) (void *user_data, uint32_t index, uint8_t is_op_success)
typedef uint32_t(* cryptodev_sym_raw_dequeue_burst_t) (void *qp, uint8_t *drv_ctx, rte_cryptodev_raw_get_dequeue_count_t get_dequeue_count, uint32_t max_nb_to_dequeue, rte_cryptodev_raw_post_dequeue_t post_dequeue, void **out_user_data, uint8_t is_user_data_array, uint32_t *n_success, int *dequeue_status)
typedef void *(* cryptodev_sym_raw_dequeue_t) (void *qp, uint8_t *drv_ctx, int *dequeue_status, enum rte_crypto_op_status *op_status)</code></pre><h3>Enumerations</h3><p>enum rte_cryptodev_event_type { RTE_CRYPTODEV_EVENT_UNKNOWN, RTE_CRYPTODEV_EVENT_ERROR, RTE_CRYPTODEV_EVENT_MAX }</p><h3>Functions</h3><pre><code>const struct rte_cryptodev_symmetric_capability * rte_cryptodev_sym_capability_get (uint8_t dev_id, const struct rte_cryptodev_sym_capability_idx *idx)
const struct rte_cryptodev_asymmetric_xform_capability * rte_cryptodev_asym_capability_get (uint8_t dev_id, const struct rte_cryptodev_asym_capability_idx *idx)
int rte_cryptodev_sym_capability_check_cipher (const struct rte_cryptodev_symmetric_capability *capability, uint16_t key_size, uint16_t iv_size)
int rte_cryptodev_sym_capability_check_auth (const struct rte_cryptodev_symmetric_capability *capability, uint16_t key_size, uint16_t digest_size, uint16_t iv_size)
int rte_cryptodev_sym_capability_check_aead (const struct rte_cryptodev_symmetric_capability *capability, uint16_t key_size, uint16_t digest_size, uint16_t aad_size, uint16_t iv_size)
int rte_cryptodev_asym_xform_capability_check_optype (const struct rte_cryptodev_asymmetric_xform_capability *capability, enum rte_crypto_asym_op_type op_type)
int rte_cryptodev_asym_xform_capability_check_modlen (const struct rte_cryptodev_asymmetric_xform_capability *capability, uint16_t modlen)
bool rte_cryptodev_asym_xform_capability_check_hash (const struct rte_cryptodev_asymmetric_xform_capability *capability, enum rte_crypto_auth_algorithm hash)
__rte_experimental int rte_cryptodev_asym_xform_capability_check_opcap (const struct rte_cryptodev_asymmetric_xform_capability *capability, enum rte_crypto_asym_op_type op_type, uint8_t cap)
int rte_cryptodev_get_cipher_algo_enum (enum rte_crypto_cipher_algorithm *algo_enum, const char *algo_string)
int rte_cryptodev_get_auth_algo_enum (enum rte_crypto_auth_algorithm *algo_enum, const char *algo_string)
int rte_cryptodev_get_aead_algo_enum (enum rte_crypto_aead_algorithm *algo_enum, const char *algo_string)
int rte_cryptodev_asym_get_xform_enum (enum rte_crypto_asym_xform_type *xform_enum, const char *xform_string)
__rte_experimental const char * rte_cryptodev_get_cipher_algo_string (enum rte_crypto_cipher_algorithm algo_enum)
__rte_experimental const char * rte_cryptodev_get_auth_algo_string (enum rte_crypto_auth_algorithm algo_enum)
__rte_experimental const char * rte_cryptodev_get_aead_algo_string (enum rte_crypto_aead_algorithm algo_enum)
__rte_experimental const char * rte_cryptodev_asym_get_xform_string (enum rte_crypto_asym_xform_type xform_enum)
const char * rte_cryptodev_get_feature_name (uint64_t flag)
int rte_cryptodev_get_dev_id (const char *name)
const char * rte_cryptodev_name_get (uint8_t dev_id)
uint8_t rte_cryptodev_count (void)
uint8_t rte_cryptodev_device_count_by_driver (uint8_t driver_id)
uint8_t rte_cryptodev_devices_get (const char *driver_name, uint8_t *devices, uint8_t nb_devices)
int rte_cryptodev_configure (uint8_t dev_id, struct rte_cryptodev_config *config)
int rte_cryptodev_start (uint8_t dev_id)
void rte_cryptodev_stop (uint8_t dev_id)
int rte_cryptodev_close (uint8_t dev_id)
int rte_cryptodev_queue_pair_setup (uint8_t dev_id, uint16_t queue_pair_id, const struct rte_cryptodev_qp_conf *qp_conf, int socket_id)
__rte_experimental int rte_cryptodev_queue_pair_reset (uint8_t dev_id, uint16_t queue_pair_id, const struct rte_cryptodev_qp_conf *qp_conf, int socket_id)
int rte_cryptodev_get_qp_status (uint8_t dev_id, uint16_t queue_pair_id)
uint16_t rte_cryptodev_queue_pair_count (uint8_t dev_id)
int rte_cryptodev_stats_get (uint8_t dev_id, struct rte_cryptodev_stats *stats)
void rte_cryptodev_stats_reset (uint8_t dev_id)
void rte_cryptodev_info_get (uint8_t dev_id, struct rte_cryptodev_info *dev_info)
int rte_cryptodev_callback_register (uint8_t dev_id, enum rte_cryptodev_event_type event, rte_cryptodev_cb_fn cb_fn, void *cb_arg)
int rte_cryptodev_callback_unregister (uint8_t dev_id, enum rte_cryptodev_event_type event, rte_cryptodev_cb_fn cb_fn, void *cb_arg)
__rte_experimental int rte_cryptodev_queue_pair_event_error_query (uint8_t dev_id, uint16_t qp_id)
RTE_TAILQ_HEAD (rte_cryptodev_cb_list, rte_cryptodev_callback)
void * rte_cryptodev_get_sec_ctx (uint8_t dev_id)
struct rte_mempool * rte_cryptodev_sym_session_pool_create (const char *name, uint32_t nb_elts, uint32_t elt_size, uint32_t cache_size, uint16_t priv_size, int socket_id)
struct rte_mempool * rte_cryptodev_asym_session_pool_create (const char *name, uint32_t nb_elts, uint32_t cache_size, uint16_t user_data_size, int socket_id)
void * rte_cryptodev_sym_session_create (uint8_t dev_id, struct rte_crypto_sym_xform *xforms, struct rte_mempool *mp)
int rte_cryptodev_asym_session_create (uint8_t dev_id, struct rte_crypto_asym_xform *xforms, struct rte_mempool *mp, void **session)
int rte_cryptodev_sym_session_free (uint8_t dev_id, void *sess)
int rte_cryptodev_asym_session_free (uint8_t dev_id, void *sess)
unsigned int rte_cryptodev_asym_get_header_session_size (void)
unsigned int rte_cryptodev_sym_get_private_session_size (uint8_t dev_id)
unsigned int rte_cryptodev_asym_get_private_session_size (uint8_t dev_id)
unsigned int rte_cryptodev_is_valid_dev (uint8_t dev_id)
int rte_cryptodev_driver_id_get (const char *name)
const char * rte_cryptodev_driver_name_get (uint8_t driver_id)
int rte_cryptodev_sym_session_set_user_data (void *sess, void *data, uint16_t size)
static uint64_t rte_cryptodev_sym_session_opaque_data_get (void *sess)
static void rte_cryptodev_sym_session_opaque_data_set (void *sess, uint64_t opaque)
void * rte_cryptodev_sym_session_get_user_data (void *sess)
int rte_cryptodev_asym_session_set_user_data (void *sess, void *data, uint16_t size)
void * rte_cryptodev_asym_session_get_user_data (void *sess)
uint32_t rte_cryptodev_sym_cpu_crypto_process (uint8_t dev_id, void *sess, union rte_crypto_sym_ofs ofs, struct rte_crypto_sym_vec *vec)
int rte_cryptodev_get_raw_dp_ctx_size (uint8_t dev_id)
int rte_cryptodev_session_event_mdata_set (uint8_t dev_id, void *sess, enum rte_crypto_op_type op_type, enum rte_crypto_op_sess_type sess_type, void *ev_mdata, uint16_t size)
int rte_cryptodev_configure_raw_dp_ctx (uint8_t dev_id, uint16_t qp_id, struct rte_crypto_raw_dp_ctx *ctx, enum rte_crypto_op_sess_type sess_type, union rte_cryptodev_session_ctx session_ctx, uint8_t is_update)
uint32_t rte_cryptodev_raw_enqueue_burst (struct rte_crypto_raw_dp_ctx *ctx, struct rte_crypto_sym_vec *vec, union rte_crypto_sym_ofs ofs, void **user_data, int *enqueue_status)
static __rte_experimental __rte_always_inline int rte_cryptodev_raw_enqueue (struct rte_crypto_raw_dp_ctx *ctx, struct rte_crypto_vec *data_vec, uint16_t n_data_vecs, union rte_crypto_sym_ofs ofs, struct rte_crypto_va_iova_ptr *iv, struct rte_crypto_va_iova_ptr *digest, struct rte_crypto_va_iova_ptr *aad_or_auth_iv, void *user_data)
int rte_cryptodev_raw_enqueue_done (struct rte_crypto_raw_dp_ctx *ctx, uint32_t n)
uint32_t rte_cryptodev_raw_dequeue_burst (struct rte_crypto_raw_dp_ctx *ctx, rte_cryptodev_raw_get_dequeue_count_t get_dequeue_count, uint32_t max_nb_to_dequeue, rte_cryptodev_raw_post_dequeue_t post_dequeue, void **out_user_data, uint8_t is_user_data_array, uint32_t *n_success, int *dequeue_status)
static __rte_experimental __rte_always_inline void * rte_cryptodev_raw_dequeue (struct rte_crypto_raw_dp_ctx *ctx, int *dequeue_status, enum rte_crypto_op_status *op_status)
int rte_cryptodev_raw_dequeue_done (struct rte_crypto_raw_dp_ctx *ctx, uint32_t n)
struct rte_cryptodev_cb * rte_cryptodev_add_enq_callback (uint8_t dev_id, uint16_t qp_id, rte_cryptodev_callback_fn cb_fn, void *cb_arg)
int rte_cryptodev_remove_enq_callback (uint8_t dev_id, uint16_t qp_id, struct rte_cryptodev_cb *cb)
struct rte_cryptodev_cb * rte_cryptodev_add_deq_callback (uint8_t dev_id, uint16_t qp_id, rte_cryptodev_callback_fn cb_fn, void *cb_arg)
int rte_cryptodev_remove_deq_callback (uint8_t dev_id, uint16_t qp_id, struct rte_cryptodev_cb *cb)
static uint16_t rte_cryptodev_dequeue_burst (uint8_t dev_id, uint16_t qp_id, struct rte_crypto_op **ops, uint16_t nb_ops)
static uint16_t rte_cryptodev_enqueue_burst (uint8_t dev_id, uint16_t qp_id, struct rte_crypto_op **ops, uint16_t nb_ops)
static __rte_experimental int rte_cryptodev_qp_depth_used (uint8_t dev_id, uint16_t qp_id)</code></pre><h2>Detailed Description</h2>
<p>RTE Cryptographic Device APIs</p>

<p>Defines RTE Crypto Device APIs for the provisioning of cipher and authentication operations.</p>
<p>Definition in file <b>rte_cryptodev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define rte_crypto_op_ctod_offset( c, t, o)</h3>
<p><b>Value:</b></p>
<pre>    ((t)((char *)(c) + (o)))</pre>

<p>A macro that points to an offset from the start of the crypto operation structure (<b>rte_crypto_op</b>)</p>

<p>The returned pointer is cast to type t.</p>

<p><b>Parameters</b></p>
<p><i>c</i> The crypto operation.
<br/>
<i>o</i> The offset from the start of the crypto operation.
<br/>
<i>t</i> The type to cast the result into.</p>
<p>Definition at line <b>64</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define rte_crypto_op_ctophys_offset( c, o)</h3>
<p><b>Value:</b></p>
<pre>    (rte_iova_t)((c)-&gt;phys_addr + (o))</pre>

<p>A macro that returns the physical address that points to an offset from the start of the crypto operation (<b>rte_crypto_op</b>)</p>

<p><b>Parameters</b></p>
<p><i>c</i> The crypto operation.
<br/>
<i>o</i> The offset from the start of the crypto operation to calculate address from.</p>
<p>Definition at line <b>78</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTO_CIPHER_DATA_UNIT_LEN_512_BYTES <b>RTE_BIT32</b>(0)</h3>
<p>Data-unit supported lengths of cipher algorithms. A bit can represent any set of data-unit sizes (single size, multiple size, range, etc).</p>
<p>Definition at line <b>100</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_END_OF_CAPABILITIES_LIST()</h3>
<p><b>Value:</b></p>
<pre>    { RTE_CRYPTO_OP_TYPE_UNDEFINED }</pre>

<p>Macro used at end of crypto PMD list</p>
<p>Definition at line <b>508</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_SYMMETRIC_CRYPTO (1ULL &lt;&lt; 0)</h3>
<p>Crypto device supported feature flags</p>

<p>Note: New features flags should be added to the end of the list</p>

<p>Keep these flags synchronised with <b>rte_cryptodev_get_feature_name()</b> Symmetric crypto operations are supported</p>
<p>Definition at line <b>520</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_ASYMMETRIC_CRYPTO (1ULL &lt;&lt; 1)</h3>
<p>Asymmetric crypto operations are supported</p>
<p>Definition at line <b>522</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_SYM_OPERATION_CHAINING (1ULL &lt;&lt; 2)</h3>
<p>Chaining symmetric crypto operations are supported</p>
<p>Definition at line <b>524</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CPU_SSE (1ULL &lt;&lt; 3)</h3>
<p>Utilises CPU SIMD SSE instructions</p>
<p>Definition at line <b>526</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CPU_AVX (1ULL &lt;&lt; 4)</h3>
<p>Utilises CPU SIMD AVX instructions</p>
<p>Definition at line <b>528</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CPU_AVX2 (1ULL &lt;&lt; 5)</h3>
<p>Utilises CPU SIMD AVX2 instructions</p>
<p>Definition at line <b>530</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CPU_AESNI (1ULL &lt;&lt; 6)</h3>
<p>Utilises CPU AES-NI instructions</p>
<p>Definition at line <b>532</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_HW_ACCELERATED (1ULL &lt;&lt; 7)</h3>
<p>Operations are off-loaded to an external hardware accelerator</p>
<p>Definition at line <b>534</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CPU_AVX512 (1ULL &lt;&lt; 8)</h3>
<p>Utilises CPU SIMD AVX512 instructions</p>
<p>Definition at line <b>538</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_IN_PLACE_SGL (1ULL &lt;&lt; 9)</h3>
<p>In-place Scatter-gather (SGL) buffers, with multiple segments, are supported</p>
<p>Definition at line <b>540</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_OOP_SGL_IN_SGL_OUT (1ULL &lt;&lt; 10)</h3>
<p>Out-of-place Scatter-gather (SGL) buffers are supported in input and output</p>
<p>Definition at line <b>544</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_OOP_SGL_IN_LB_OUT (1ULL &lt;&lt; 11)</h3>
<p>Out-of-place Scatter-gather (SGL) buffers are supported in input, combined with linear buffers (LB), with a single segment in output</p>
<p>Definition at line <b>548</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_OOP_LB_IN_SGL_OUT (1ULL &lt;&lt; 12)</h3>
<p>Out-of-place Scatter-gather (SGL) buffers are supported in output, combined with linear buffers (LB) in input</p>
<p>Definition at line <b>553</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_OOP_LB_IN_LB_OUT (1ULL &lt;&lt; 13)</h3>
<p>Out-of-place linear buffers (LB) are supported in input and output</p>
<p>Definition at line <b>557</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CPU_NEON (1ULL &lt;&lt; 14)</h3>
<p>Utilises CPU NEON instructions</p>
<p>Definition at line <b>559</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CPU_ARM_CE (1ULL &lt;&lt; 15)</h3>
<p>Utilises ARM CPU Cryptographic Extensions</p>
<p>Definition at line <b>561</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_SECURITY (1ULL &lt;&lt; 16)</h3>
<p>Support Security Protocol Processing</p>
<p>Definition at line <b>563</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_RSA_PRIV_OP_KEY_EXP (1ULL &lt;&lt; 17)</h3>
<p>Support RSA Private Key OP with exponent</p>
<p>Definition at line <b>565</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_RSA_PRIV_OP_KEY_QT (1ULL &lt;&lt; 18)</h3>
<p>Support RSA Private Key OP with CRT (quintuple) Keys</p>
<p>Definition at line <b>567</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_DIGEST_ENCRYPTED (1ULL &lt;&lt; 19)</h3>
<p>Support encrypted-digest operations where digest is appended to data</p>
<p>Definition at line <b>569</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_ASYM_SESSIONLESS (1ULL &lt;&lt; 20)</h3>
<p>Support asymmetric session-less operations</p>
<p>Definition at line <b>571</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_SYM_CPU_CRYPTO (1ULL &lt;&lt; 21)</h3>
<p>Support symmetric cpu-crypto processing</p>
<p>Definition at line <b>573</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_SYM_SESSIONLESS (1ULL &lt;&lt; 22)</h3>
<p>Support symmetric session-less operations</p>
<p>Definition at line <b>575</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_NON_BYTE_ALIGNED_DATA (1ULL &lt;&lt; 23)</h3>
<p>Support operations on data which is not byte aligned</p>
<p>Definition at line <b>577</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_SYM_RAW_DP (1ULL &lt;&lt; 24)</h3>
<p>Support accelerator specific symmetric raw data-path APIs</p>
<p>Definition at line <b>579</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CIPHER_MULTIPLE_DATA_UNITS (1ULL &lt;&lt; 25)</h3>
<p>Support operations on multiple data-units message</p>
<p>Definition at line <b>581</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_CIPHER_WRAPPED_KEY (1ULL &lt;&lt; 26)</h3>
<p>Support wrapped key in cipher xform</p>
<p>Definition at line <b>583</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_SECURITY_INNER_CSUM (1ULL &lt;&lt; 27)</h3>
<p>Support inner checksum computation/verification</p>
<p>Definition at line <b>585</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_SECURITY_RX_INJECT (1ULL &lt;&lt; 28)</h3>
<p>Support Rx injection after security processing</p>
<p>Definition at line <b>587</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_FF_MLDSA_SIGN_PREHASH (1ULL &lt;&lt; 29)</h3>
<p>Support Pre Hash ML-DSA Signature Generation</p>
<p>Definition at line <b>589</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_QP_PRIORITY_HIGHEST 0</h3>
<p>Highest priority of a cryptodev queue pair</p>
<p><b>See also</b></p>
<p><b>rte_cryptodev_queue_pair_setup()</b>, <b>rte_cryptodev_enqueue_burst()</b></p>
<p>Definition at line <b>646</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_QP_PRIORITY_NORMAL 128</h3>
<p>Normal priority of a cryptodev queue pair</p>
<p><b>See also</b></p>
<p><b>rte_cryptodev_queue_pair_setup()</b>, <b>rte_cryptodev_enqueue_burst()</b></p>
<p>Definition at line <b>650</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_QP_PRIORITY_LOWEST 255</h3>
<p>Lowest priority of a cryptodev queue pair</p>
<p><b>See also</b></p>
<p><b>rte_cryptodev_queue_pair_setup()</b>, <b>rte_cryptodev_enqueue_burst()</b></p>
<p>Definition at line <b>654</b> of file <b>rte_cryptodev.h</b>.</p> <h3>#define RTE_CRYPTODEV_NAME_MAX_LEN (64)</h3>
<p>Max length of name of crypto PMD</p>
<p>Definition at line <b>726</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint16_t(* rte_cryptodev_callback_fn) (uint16_t dev_id, uint16_t qp_id, struct <b>rte_crypto_op</b> **ops, uint16_t nb_ops, void *user_param)</h3>
<p>Function type used for processing crypto ops when enqueue/dequeue burst is called.</p>

<p>The callback function is called on enqueue/dequeue burst immediately.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair on which ops are enqueued/dequeued. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_cryptodev_configure</i>.
<br/>
<i>ops</i> The address of an array of <i>nb_ops</i> pointers to <i></i><b>rte_crypto_op</b><i></i><b> structures which contain the crypto operations to be processed.</b>
<br/>
<i>nb_ops</i> The number of operations to process.
<br/>
<i>user_param</i> The arbitrary user parameter passed in by the application when the callback was originally registered.</p>
<p><b>Returns</b></p>
<p>The number of ops to be enqueued to the crypto device.</p>
<p>Definition at line <b>697</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>typedef</b> void(* rte_cryptodev_cb_fn) (uint8_t dev_id, enum <b>rte_cryptodev_event_type</b> event, void *cb_arg)</h3>
<p>Typedef for application callback function to be registered by application software for notification of device events</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Crypto device identifier
<br/>
<i>event</i> Crypto device event to register for notification of.
<br/>
<i>cb_arg</i> User specified parameter to be passed as to passed to users callback function.</p>
<p>Definition at line <b>709</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>typedef</b> uint32_t(* cryptodev_sym_raw_enqueue_burst_t) (void *qp, uint8_t *drv_ctx, struct <b>rte_crypto_sym_vec</b> *vec, union <b>rte_crypto_sym_ofs</b> ofs, void *user_data[], int *enqueue_status)</h3>
<p>Enqueue a vectorized operation descriptor into the device queue but the driver may or may not start processing until <b>rte_cryptodev_raw_enqueue_done()</b> is called.</p>

<p><b>Parameters</b></p>
<p><i>qp</i> Driver specific queue pair data.
<br/>
<i>drv_ctx</i> Driver specific context data.
<br/>
<i>vec</i> Vectorized operation descriptor.
<br/>
<i>ofs</i> Start and stop offsets for auth and cipher operations.
<br/>
<i>user_data</i> The array of user data for dequeue later.
<br/>
<i>enqueue_status</i> Driver written value to specify the enqueue status. Possible values:</p><ul> <li>1: The number of operations returned are enqueued successfully.</li> <li>0: The number of operations returned are cached into the queue but are not processed until <b>rte_cryptodev_raw_enqueue_done()</b> is called.</li> <li>negative integer: Error occurred.</li>
</ul> <p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of operations in the descriptor successfully enqueued or cached into the queue but not enqueued yet, depends on the &quot;enqueue_status&quot; value.</dd>
</dl> <p>Definition at line <b>1452</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>typedef</b> int(* cryptodev_sym_raw_enqueue_t) (void *qp, uint8_t *drv_ctx, struct <b>rte_crypto_vec</b> *data_vec, uint16_t n_data_vecs, union <b>rte_crypto_sym_ofs</b> ofs, struct <b>rte_crypto_va_iova_ptr</b> *iv, struct <b>rte_crypto_va_iova_ptr</b> *digest, struct <b>rte_crypto_va_iova_ptr</b> *aad_or_auth_iv, void *user_data)</h3>
<p>Enqueue single raw data vector into the device queue but the driver may or may not start processing until <b>rte_cryptodev_raw_enqueue_done()</b> is called.</p>

<p><b>Parameters</b></p>
<p><i>qp</i> Driver specific queue pair data.
<br/>
<i>drv_ctx</i> Driver specific context data.
<br/>
<i>data_vec</i> The buffer data vector.
<br/>
<i>n_data_vecs</i> Number of buffer data vectors.
<br/>
<i>ofs</i> Start and stop offsets for auth and cipher operations.
<br/>
<i>iv</i> IV virtual and IOVA addresses
<br/>
<i>digest</i> digest virtual and IOVA addresses
<br/>
<i>aad_or_auth_iv</i> AAD or auth IV virtual and IOVA addresses, depends on the algorithm used.
<br/>
<i>user_data</i> The user data.</p>
<p><b>Returns</b></p> <ul> <li>1: The data vector is enqueued successfully.</li> <li>0: The data vector is cached into the queue but is not processed until <b>rte_cryptodev_raw_enqueue_done()</b> is called.</li> <li>negative integer: failure.</li>
</ul> <p>Definition at line <b>1477</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>typedef</b> int(* cryptodev_sym_raw_operation_done_t) (void *qp, uint8_t *drv_ctx, uint32_t n)</h3>
<p>Inform the cryptodev queue pair to start processing or finish dequeuing all enqueued/dequeued operations.</p>

<p><b>Parameters</b></p>
<p><i>qp</i> Driver specific queue pair data.
<br/>
<i>drv_ctx</i> Driver specific context data.
<br/>
<i>n</i> The total number of processed operations.</p>
<p><b>Returns</b></p> <ul> <li>On success return 0.</li> <li>On failure return negative integer.</li>
</ul> <p>Definition at line <b>1496</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>typedef</b> uint32_t(* rte_cryptodev_raw_get_dequeue_count_t) (void *user_data)</h3>
<p>Typedef that the user provided for the driver to get the dequeue count. The function may return a fixed number or the number parsed from the user data stored in the first processed operation.</p>

<p><b>Parameters</b></p>
<p><i>user_data</i> Dequeued user data.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of operations to be dequeued.</dd>
</dl> <p>Definition at line <b>1508</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>typedef</b> void(* rte_cryptodev_raw_post_dequeue_t) (void *user_data, uint32_t index, uint8_t is_op_success)</h3>
<p>Typedef that the user provided to deal with post dequeue operation, such as filling status.</p>

<p><b>Parameters</b></p>
<p><i>user_data</i> Dequeued user data.
<br/>
<i>index</i> Index number of the processed descriptor.
<br/>
<i>is_op_success</i> Operation status provided by the driver.</p>
<p>Definition at line <b>1518</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>typedef</b> uint32_t(* cryptodev_sym_raw_dequeue_burst_t) (void *qp, uint8_t *drv_ctx, <b>rte_cryptodev_raw_get_dequeue_count_t</b> get_dequeue_count, uint32_t max_nb_to_dequeue, <b>rte_cryptodev_raw_post_dequeue_t</b> post_dequeue, void **out_user_data, uint8_t is_user_data_array, uint32_t *n_success, int *dequeue_status)</h3>
<p>Dequeue a burst of symmetric crypto processing.</p>

<p><b>Parameters</b></p>
<p><i>qp</i> Driver specific queue pair data.
<br/>
<i>drv_ctx</i> Driver specific context data.
<br/>
<i>get_dequeue_count</i> User provided callback function to obtain dequeue operation count.
<br/>
<i>max_nb_to_dequeue</i> When get_dequeue_count is NULL this value is used to pass the maximum number of operations to be dequeued.
<br/>
<i>post_dequeue</i> User provided callback function to post-process a dequeued operation.
<br/>
<i>out_user_data</i> User data pointer array to be retrieve from device queue. In case of <i>is_user_data_array</i> is set there should be enough room to store all user data.
<br/>
<i>is_user_data_array</i> Set 1 if every dequeued user data will be written into out_user_data array. Set 0 if only the first user data will be written into out_user_data array.
<br/>
<i>n_success</i> Driver written value to specific the total successful operations count.
<br/>
<i>dequeue_status</i> Driver written value to specify the dequeue status. Possible values:</p><ul> <li>1: Successfully dequeued the number of operations returned. The user data previously set during enqueue is stored in the &quot;out_user_data&quot;.</li> <li>0: The number of operations returned are completed and the user data is stored in the &quot;out_user_data&quot;, but they are not freed from the queue until <b>rte_cryptodev_raw_dequeue_done()</b> is called.</li> <li>negative integer: Error occurred.</li>
</ul> <p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of operations dequeued or completed but not freed from the queue, depends on &quot;dequeue_status&quot; value.</dd>
</dl> <p>Definition at line <b>1562</b> of file <b>rte_cryptodev.h</b>.</p> <h3><b>typedef</b> void *(* cryptodev_sym_raw_dequeue_t) (void *qp, uint8_t *drv_ctx, int *dequeue_status, enum <b>rte_crypto_op_status</b> *op_status)</h3>
<p>Dequeue a symmetric crypto processing.</p>

<p><b>Parameters</b></p>
<p><i>qp</i> Driver specific queue pair data.
<br/>
<i>drv_ctx</i> Driver specific context data.
<br/>
<i>dequeue_status</i> Driver written value to specify the dequeue status. Possible values:</p><ul> <li>1: Successfully dequeued a operation. The user data is returned.</li> <li>0: The first operation in the queue is completed and the user data previously set during enqueue is returned, but it is not freed from the queue until <b>rte_cryptodev_raw_dequeue_done()</b> is called.</li> <li>negative integer: Error occurred.</li>
</ul>
<p><i>op_status</i> Driver written value to specify operation status.</p> <p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The user data pointer retrieved from device queue or NULL if no operation is ready for dequeue.</dd>
</dl> <p>Definition at line <b>1593</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_cryptodev_event_type</b></h3>
<p>Definitions of Crypto device event types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTODEV_EVENT_UNKNOWN </i></b></dt> 
<dd>unknown event type</dd> 
<dt><b><i>RTE_CRYPTODEV_EVENT_ERROR </i></b></dt> 
<dd>error interrupt event</dd> 
<dt><b><i>RTE_CRYPTODEV_EVENT_MAX </i></b></dt> 
<dd>max value of this enum</dd>
</dl>
<p>Definition at line <b>639</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Function Documentation</h2> <h3>const struct <b>rte_cryptodev_symmetric_capability</b> * rte_cryptodev_sym_capability_get (uint8_t dev_id, const struct <b>rte_cryptodev_sym_capability_idx</b> * idx)</h3>
<p>Provide capabilities available for defined device and algorithm</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>idx</i> Description of crypto algorithms.</p>
<p><b>Returns</b></p> <ul> <li>Return description of the symmetric crypto capability if exist.</li> <li>Return NULL if the capability not exist.</li>
</ul> <h3>const struct <b>rte_cryptodev_asymmetric_xform_capability</b> * rte_cryptodev_asym_capability_get (uint8_t dev_id, const struct <b>rte_cryptodev_asym_capability_idx</b> * idx)</h3>
<p>Provide capabilities available for defined device and xform</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>idx</i> Description of asym crypto xform.</p>
<p><b>Returns</b></p> <ul> <li>Return description of the asymmetric crypto capability if exist.</li> <li>Return NULL if the capability not exist.</li>
</ul> <h3>int rte_cryptodev_sym_capability_check_cipher (const struct <b>rte_cryptodev_symmetric_capability</b> * capability, uint16_t key_size, uint16_t iv_size)</h3>
<p>Check if key size and initial vector are supported in crypto cipher capability</p>

<p><b>Parameters</b></p>
<p><i>capability</i> Description of the symmetric crypto capability.
<br/>
<i>key_size</i> Cipher key size.
<br/>
<i>iv_size</i> Cipher initial vector size.</p>
<p><b>Returns</b></p> <ul> <li>Return 0 if the parameters are in range of the capability.</li> <li>Return -1 if the parameters are out of range of the capability.</li>
</ul> <h3>int rte_cryptodev_sym_capability_check_auth (const struct <b>rte_cryptodev_symmetric_capability</b> * capability, uint16_t key_size, uint16_t digest_size, uint16_t iv_size)</h3>
<p>Check if key size and initial vector are supported in crypto auth capability</p>

<p><b>Parameters</b></p>
<p><i>capability</i> Description of the symmetric crypto capability.
<br/>
<i>key_size</i> Auth key size.
<br/>
<i>digest_size</i> Auth digest size.
<br/>
<i>iv_size</i> Auth initial vector size.</p>
<p><b>Returns</b></p> <ul> <li>Return 0 if the parameters are in range of the capability.</li> <li>Return -1 if the parameters are out of range of the capability.</li>
</ul> <h3>int rte_cryptodev_sym_capability_check_aead (const struct <b>rte_cryptodev_symmetric_capability</b> * capability, uint16_t key_size, uint16_t digest_size, uint16_t aad_size, uint16_t iv_size)</h3>
<p>Check if key, digest, AAD and initial vector sizes are supported in crypto AEAD capability</p>

<p><b>Parameters</b></p>
<p><i>capability</i> Description of the symmetric crypto capability.
<br/>
<i>key_size</i> AEAD key size.
<br/>
<i>digest_size</i> AEAD digest size.
<br/>
<i>aad_size</i> AEAD AAD size.
<br/>
<i>iv_size</i> AEAD IV size.</p>
<p><b>Returns</b></p> <ul> <li>Return 0 if the parameters are in range of the capability.</li> <li>Return -1 if the parameters are out of range of the capability.</li>
</ul> <h3>int rte_cryptodev_asym_xform_capability_check_optype (const struct <b>rte_cryptodev_asymmetric_xform_capability</b> * capability, enum <b>rte_crypto_asym_op_type</b> op_type)</h3>
<p>Check if op type is supported</p>

<p><b>Parameters</b></p>
<p><i>capability</i> Description of the asymmetric crypto capability.
<br/>
<i>op_type</i> op type</p>
<p><b>Returns</b></p> <ul> <li>Return 1 if the op type is supported</li> <li>Return 0 if unsupported</li>
</ul> <h3>int rte_cryptodev_asym_xform_capability_check_modlen (const struct <b>rte_cryptodev_asymmetric_xform_capability</b> * capability, uint16_t modlen)</h3>
<p>Check if modulus length is in supported range</p>

<p><b>Parameters</b></p>
<p><i>capability</i> Description of the asymmetric crypto capability.
<br/>
<i>modlen</i> modulus length.</p>
<p><b>Returns</b></p> <ul> <li>Return 0 if the parameters are in range of the capability.</li> <li>Return -1 if the parameters are out of range of the capability.</li>
</ul> <h3>bool rte_cryptodev_asym_xform_capability_check_hash (const struct <b>rte_cryptodev_asymmetric_xform_capability</b> * capability, enum <b>rte_crypto_auth_algorithm</b> hash)</h3>
<p>Check if hash algorithm is supported.</p>

<p><b>Parameters</b></p>
<p><i>capability</i> Asymmetric crypto capability.
<br/>
<i>hash</i> Hash algorithm.</p>
<p><b>Returns</b></p> <ul> <li>Return true if the hash algorithm is supported.</li> <li>Return false if the hash algorithm is not supported.</li>
</ul> <h3>__rte_experimental int rte_cryptodev_asym_xform_capability_check_opcap (const struct <b>rte_cryptodev_asymmetric_xform_capability</b> * capability, enum <b>rte_crypto_asym_op_type</b> op_type, uint8_t cap)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Check if op capability is supported</p>

<p><b>Parameters</b></p>
<p><i>capability</i> Description of the asymmetric crypto capability.
<br/>
<i>op_type</i> op type
<br/>
<i>cap</i> op capability</p>
<p><b>Returns</b></p> <ul> <li>Return 1 if the op capability is supported</li> <li>Return 0 if unsupported</li>
</ul> <h3>int rte_cryptodev_get_cipher_algo_enum (enum <b>rte_crypto_cipher_algorithm</b> * algo_enum, const char * algo_string)</h3>
<p>Provide the cipher algorithm enum, given an algorithm string</p>

<p><b>Parameters</b></p>
<p><i>algo_enum</i> A pointer to the cipher algorithm enum to be filled
<br/>
<i>algo_string</i> Authentication algo string</p>
<p><b>Returns</b></p> <ul> <li>Return -1 if string is not valid</li> <li>Return 0 is the string is valid</li>
</ul> <h3>int rte_cryptodev_get_auth_algo_enum (enum <b>rte_crypto_auth_algorithm</b> * algo_enum, const char * algo_string)</h3>
<p>Provide the authentication algorithm enum, given an algorithm string</p>

<p><b>Parameters</b></p>
<p><i>algo_enum</i> A pointer to the authentication algorithm enum to be filled
<br/>
<i>algo_string</i> Authentication algo string</p>
<p><b>Returns</b></p> <ul> <li>Return -1 if string is not valid</li> <li>Return 0 is the string is valid</li>
</ul> <h3>int rte_cryptodev_get_aead_algo_enum (enum <b>rte_crypto_aead_algorithm</b> * algo_enum, const char * algo_string)</h3>
<p>Provide the AEAD algorithm enum, given an algorithm string</p>

<p><b>Parameters</b></p>
<p><i>algo_enum</i> A pointer to the AEAD algorithm enum to be filled
<br/>
<i>algo_string</i> AEAD algorithm string</p>
<p><b>Returns</b></p> <ul> <li>Return -1 if string is not valid</li> <li>Return 0 is the string is valid</li>
</ul> <h3>int rte_cryptodev_asym_get_xform_enum (enum <b>rte_crypto_asym_xform_type</b> * xform_enum, const char * xform_string)</h3>
<p>Provide the Asymmetric xform enum, given an xform string</p>

<p><b>Parameters</b></p>
<p><i>xform_enum</i> A pointer to the xform type enum to be filled
<br/>
<i>xform_string</i> xform string</p>
<p><b>Returns</b></p> <ul> <li>Return -1 if string is not valid</li> <li>Return 0 if the string is valid</li>
</ul> <h3>__rte_experimental const char * rte_cryptodev_get_cipher_algo_string (enum <b>rte_crypto_cipher_algorithm</b> algo_enum)</h3>
<p>Provide the cipher algorithm string, given an algorithm enum.</p>

<p><b>Parameters</b></p>
<p><i>algo_enum</i> cipher algorithm enum</p>
<p><b>Returns</b></p> <ul> <li>Return NULL if enum is not valid</li> <li>Return algo_string corresponding to enum</li>
</ul> <h3>__rte_experimental const char * rte_cryptodev_get_auth_algo_string (enum <b>rte_crypto_auth_algorithm</b> algo_enum)</h3>
<p>Provide the authentication algorithm string, given an algorithm enum.</p>

<p><b>Parameters</b></p>
<p><i>algo_enum</i> auth algorithm enum</p>
<p><b>Returns</b></p> <ul> <li>Return NULL if enum is not valid</li> <li>Return algo_string corresponding to enum</li>
</ul> <h3>__rte_experimental const char * rte_cryptodev_get_aead_algo_string (enum <b>rte_crypto_aead_algorithm</b> algo_enum)</h3>
<p>Provide the AEAD algorithm string, given an algorithm enum.</p>

<p><b>Parameters</b></p>
<p><i>algo_enum</i> AEAD algorithm enum</p>
<p><b>Returns</b></p> <ul> <li>Return NULL if enum is not valid</li> <li>Return algo_string corresponding to enum</li>
</ul> <h3>__rte_experimental const char * rte_cryptodev_asym_get_xform_string (enum <b>rte_crypto_asym_xform_type</b> xform_enum)</h3>
<p>Provide the Asymmetric xform string, given an xform enum.</p>

<p><b>Parameters</b></p>
<p><i>xform_enum</i> xform type enum</p>
<p><b>Returns</b></p> <ul> <li>Return NULL, if enum is not valid.</li> <li>Return xform string, for valid enum.</li>
</ul> <h3>const char * rte_cryptodev_get_feature_name (uint64_t flag)</h3>
<p>Get the name of a crypto device feature flag</p>

<p><b>Parameters</b></p>
<p><i>flag</i> The mask describing the flag.</p>
<p><b>Returns</b></p>
<p>The name of this flag, or NULL if it's not a valid feature flag.</p> <h3>int rte_cryptodev_get_dev_id (const char * name)</h3>
<p>Get the device identifier for the named crypto device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> device name to select the device structure.</p>
<p><b>Returns</b></p> <ul> <li>Returns crypto device identifier on success.</li> <li>Return -1 on failure to find named crypto device.</li>
</ul> <h3>const char * rte_cryptodev_name_get (uint8_t dev_id)</h3>
<p>Get the crypto device name given a device identifier.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device</p>
<p><b>Returns</b></p> <ul> <li>Returns crypto device name.</li> <li>Returns NULL if crypto device is not present.</li>
</ul> <h3>uint8_t rte_cryptodev_count (void )</h3>
<p>Get the total number of crypto devices that have been successfully initialised.</p>

<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The total number of usable crypto devices.</dd>
</dl> <h3>uint8_t rte_cryptodev_device_count_by_driver (uint8_t driver_id)</h3>
<p>Get number of crypto device defined type.</p>

<p><b>Parameters</b></p>
<p><i>driver_id</i> driver identifier.</p>
<p><b>Returns</b></p>
<p>Returns number of crypto device.</p> <h3>uint8_t rte_cryptodev_devices_get (const char * driver_name, uint8_t * devices, uint8_t nb_devices)</h3>
<p>Get number and identifiers of attached crypto devices that use the same crypto driver.</p>

<p><b>Parameters</b></p>
<p><i>driver_name</i> driver name.
<br/>
<i>devices</i> output devices identifiers.
<br/>
<i>nb_devices</i> maximal number of devices.</p>
<p><b>Returns</b></p>
<p>Returns number of attached crypto device.</p> <h3>int rte_cryptodev_configure (uint8_t dev_id, struct <b>rte_cryptodev_config</b> * config)</h3>
<p>Configure a device.</p>

<p>This function must be invoked first before any other function in the API. This function can also be re-invoked when a device is in the stopped state.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>config</i> The crypto device configuration structure.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device configured.</li> <li>&lt;0: Error code returned by the driver configuration function.</li>
</ul> <h3>int rte_cryptodev_start (uint8_t dev_id)</h3>
<p>Start an device.</p>

<p>The device start step is the last one and consists of setting the configured offload features and in starting the transmit and the receive units of the device. On success, all basic functions exported by the API (link status, receive/transmit, and so on) can be invoked.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device started.</li> <li>&lt;0: Error code of the driver device start function.</li>
</ul> <h3>void rte_cryptodev_stop (uint8_t dev_id)</h3>
<p>Stop an device. The device can be restarted with a call to <b>rte_cryptodev_start()</b></p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p> <h3>int rte_cryptodev_close (uint8_t dev_id)</h3>
<p>Close an device. The device cannot be restarted!</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0 on successfully closing device</li> <li>&lt;0 on failure to close device</li>
</ul> <h3>int rte_cryptodev_queue_pair_setup (uint8_t dev_id, uint16_t queue_pair_id, const struct <b>rte_cryptodev_qp_conf</b> * qp_conf, int socket_id)</h3>
<p>Allocate and set up a receive queue pair for a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_pair_id</i> The index of the queue pairs to set up. The value must be in the range [0, nb_queue_pair</p><dl> 
<dt>•</dt> 
<dd>1] previously supplied to <b>rte_cryptodev_configure()</b>.</dd>
</dl>
<p><i>qp_conf</i> The pointer to the configuration data to be used for the queue pair. <br/> <i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the DMA memory allocated for the receive queue pair.</p> <p><b>Returns</b></p> <ul> <li>0: Success, queue pair correctly set up.</li> <li>&lt;0: Queue pair configuration failed</li>
</ul> <h3>__rte_experimental int rte_cryptodev_queue_pair_reset (uint8_t dev_id, uint16_t queue_pair_id, const struct <b>rte_cryptodev_qp_conf</b> * qp_conf, int socket_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Reset a queue pair for a device. The caller of this API must ensure that, there are no enqueues to the queue and there are no pending/inflight packets in the queue when the API is called. The API can reconfigure the queue pair when the queue pair configuration data is provided.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_pair_id</i> The index of the queue pairs to set up. The value must be in the range [0, nb_queue_pair - 1] previously supplied to <b>rte_cryptodev_configure()</b>.
<br/>
<i>qp_conf</i> The pointer to configuration data to be used for the queue pair. It should be NULL, if the API is called from an interrupt context.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the DMA memory allocated for the queue pair.</p>
<p><b>Returns</b></p> <ul> <li>0: Queue pair is reset successfully.</li> <li>ENOTSUP: If the operation is not supported by the PMD.</li> <li>&lt;0: Queue pair reset failed</li>
</ul> <h3>int rte_cryptodev_get_qp_status (uint8_t dev_id, uint16_t queue_pair_id)</h3>
<p>Get the status of queue pairs setup on a specific crypto device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Crypto device identifier.
<br/>
<i>queue_pair_id</i> The index of the queue pairs to set up. The value must be in the range [0, nb_queue_pair</p><dl> 
<dt>•</dt> 
<dd>1] previously supplied to <b>rte_cryptodev_configure()</b>.</dd>
</dl> <p><b>Returns</b></p> <ul> <li>0: qp was not configured</li> <li>1: qp was configured</li> <li>-EINVAL: device was not configured</li>
</ul> <h3>uint16_t rte_cryptodev_queue_pair_count (uint8_t dev_id)</h3>
<p>Get the number of queue pairs on a specific crypto device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Crypto device identifier.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of configured queue pairs.</dd>
</dl> <h3>int rte_cryptodev_stats_get (uint8_t dev_id, struct <b>rte_cryptodev_stats</b> * stats)</h3>
<p>Retrieve the general I/O statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>stats</i> A pointer to a structure of type <i></i><b>rte_cryptodev_stats</b><i></i><b> to be filled with the values of device counters.</b></p>
<p><b>Returns</b></p> <ul> <li>Zero if successful.</li> <li>Non-zero otherwise.</li>
</ul> <h3>void rte_cryptodev_stats_reset (uint8_t dev_id)</h3>
<p>Reset the general I/O statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p> <h3>void rte_cryptodev_info_get (uint8_t dev_id, struct <b>rte_cryptodev_info</b> * dev_info)</h3>
<p>Retrieve the contextual information of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>dev_info</i> A pointer to a structure of type <i></i><b>rte_cryptodev_info</b><i></i><b> to be filled with the contextual information of the device.</b></p>
<p><b>Note</b></p>
<p>The capabilities field of dev_info is set to point to the first element of an array of struct <b>rte_cryptodev_capabilities</b>. The element after the last valid element has it's op field set to RTE_CRYPTO_OP_TYPE_UNDEFINED.</p> <h3>int rte_cryptodev_callback_register (uint8_t dev_id, enum <b>rte_cryptodev_event_type</b> event, <b>rte_cryptodev_cb_fn</b> cb_fn, void * cb_arg)</h3>
<p>Register a callback function for specific device id.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device id.
<br/>
<i>event</i> Event interested.
<br/>
<i>cb_fn</i> User supplied callback function to be called.
<br/>
<i>cb_arg</i> Pointer to the parameters for the registered callback.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_cryptodev_callback_unregister (uint8_t dev_id, enum <b>rte_cryptodev_event_type</b> event, <b>rte_cryptodev_cb_fn</b> cb_fn, void * cb_arg)</h3>
<p>Unregister a callback function for specific device id.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>event</i> Event interested.
<br/>
<i>cb_fn</i> User supplied callback function to be called.
<br/>
<i>cb_arg</i> Pointer to the parameters for the registered callback.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>__rte_experimental int rte_cryptodev_queue_pair_event_error_query (uint8_t dev_id, uint16_t qp_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Query a cryptodev queue pair if there are pending RTE_CRYPTODEV_EVENT_ERROR events.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>qp_id</i> Queue pair index to be queried.</p>
<p><b>Returns</b></p> <ul> <li>1 if requested queue has a pending event.</li> <li>0 if no pending event is found.</li> <li>a negative value on failure</li>
</ul> <h3>RTE_TAILQ_HEAD (rte_cryptodev_cb_list , rte_cryptodev_callback )</h3>
<p>Structure to keep track of registered callbacks</p> <h3>void * rte_cryptodev_get_sec_ctx (uint8_t dev_id)</h3>
<p>Get the security context for the cryptodev.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.</p>
<p><b>Returns</b></p> <ul> <li>NULL on error.</li> <li>Pointer to security context on success.</li>
</ul> <h3>struct <b>rte_mempool</b> * rte_cryptodev_sym_session_pool_create (const char * name, uint32_t nb_elts, uint32_t elt_size, uint32_t cache_size, uint16_t priv_size, int socket_id)</h3>
<p>Create a symmetric session mempool.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The unique mempool name.
<br/>
<i>nb_elts</i> The number of elements in the mempool.
<br/>
<i>elt_size</i> The size of the element. This should be the size of the cryptodev PMD session private data obtained through <b>rte_cryptodev_sym_get_private_session_size()</b> function call. For the user who wants to use the same mempool for heterogeneous PMDs this value should be the maximum value of their private session sizes. Please note the created mempool will have bigger elt size than this value as necessary session header and the possible padding are filled into each elt.
<br/>
<i>cache_size</i> The number of per-lcore cache elements
<br/>
<i>priv_size</i> The private data size of each session.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in the case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.</p>
<p><b>Returns</b></p> <ul> <li>On success returns the created session mempool pointer</li> <li>On failure returns NULL</li>
</ul> <h3>struct <b>rte_mempool</b> * rte_cryptodev_asym_session_pool_create (const char * name, uint32_t nb_elts, uint32_t cache_size, uint16_t user_data_size, int socket_id)</h3>
<p>Create an asymmetric session mempool.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The unique mempool name.
<br/>
<i>nb_elts</i> The number of elements in the mempool.
<br/>
<i>cache_size</i> The number of per-lcore cache elements
<br/>
<i>user_data_size</i> The size of user data to be placed after session private data.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in the case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.</p>
<p><b>Returns</b></p> <ul> <li>On success return mempool</li> <li>On failure returns NULL</li>
</ul> <h3>void * rte_cryptodev_sym_session_create (uint8_t dev_id, struct <b>rte_crypto_sym_xform</b> * xforms, struct <b>rte_mempool</b> * mp)</h3>
<p>Create symmetric crypto session and fill out private data for the device id, based on its device type.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> ID of device that we want the session to be used on
<br/>
<i>xforms</i> Symmetric crypto transform operations to apply on flow processed with this session
<br/>
<i>mp</i> Mempool to allocate symmetric session objects from</p>
<p><b>Returns</b></p> <ul> <li>On success return pointer to sym-session.</li> <li>On failure returns NULL and rte_errno is set to the error code:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>EINVAL on invalid arguments.</dd> 
<dt> •</dt> 
<dd>ENOMEM on memory error for session allocation.</dd> 
<dt> •</dt> 
<dd>ENOTSUP if device doesn't support session configuration.</dd>
</dl> <h3>int rte_cryptodev_asym_session_create (uint8_t dev_id, struct <b>rte_crypto_asym_xform</b> * xforms, struct <b>rte_mempool</b> * mp, void ** session)</h3>
<p>Create and initialise an asymmetric crypto session structure. Calls the PMD to configure the private session data.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> ID of device that we want the session to be used on
<br/>
<i>xforms</i> Asymmetric crypto transform operations to apply on flow processed with this session
<br/>
<i>mp</i> mempool to allocate asymmetric session objects from
<br/>
<i>session</i> void ** for session to be used</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-EINVAL on invalid arguments.</li> <li>-ENOMEM on memory error for session allocation.</li> <li>-ENOTSUP if device doesn't support session configuration.</li>
</ul> <h3>int rte_cryptodev_sym_session_free (uint8_t dev_id, void * sess)</h3>
<p>Frees session for the device id and returning it to its mempool. It is the application's responsibility to ensure that the session is not still in-flight operations using it.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> ID of device that uses the session.
<br/>
<i>sess</i> Session header to be freed.</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>-EINVAL if session is NULL or the mismatched device ids.</li>
</ul> <h3>int rte_cryptodev_asym_session_free (uint8_t dev_id, void * sess)</h3>
<p>Clears and frees asymmetric crypto session header and private data, returning it to its original mempool.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> ID of device that uses the asymmetric session.
<br/>
<i>sess</i> Session header to be freed.</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>-EINVAL if device is invalid or session is NULL.</li>
</ul> <h3>unsigned int rte_cryptodev_asym_get_header_session_size (void )</h3>
<p>Get the size of the asymmetric session header.</p>

<p><b>Returns</b></p>
<p>Size of the asymmetric header session.</p> <h3>unsigned int rte_cryptodev_sym_get_private_session_size (uint8_t dev_id)</h3>
<p>Get the size of the private symmetric session data for a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.</p>
<p><b>Returns</b></p> <ul> <li>Size of the private data, if successful</li> <li>0 if device is invalid or does not have private symmetric session</li>
</ul> <h3>unsigned int rte_cryptodev_asym_get_private_session_size (uint8_t dev_id)</h3>
<p>Get the size of the private data for asymmetric session on device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.</p>
<p><b>Returns</b></p> <ul> <li>Size of the asymmetric private data, if successful</li> <li>0 if device is invalid or does not have private session</li>
</ul> <h3>unsigned int rte_cryptodev_is_valid_dev (uint8_t dev_id)</h3>
<p>Validate if the crypto device index is valid attached crypto device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Crypto device index.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>If the device index is valid (1) or not (0).</dd>
</dl> <h3>int rte_cryptodev_driver_id_get (const char * name)</h3>
<p>Provide driver identifier.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The pointer to a driver name.</p>
<p><b>Returns</b></p>
<p>The driver type identifier or -1 if no driver found</p> <h3>const char * rte_cryptodev_driver_name_get (uint8_t driver_id)</h3>
<p>Provide driver name.</p>

<p><b>Parameters</b></p>
<p><i>driver_id</i> The driver identifier.</p>
<p><b>Returns</b></p>
<p>The driver name or null if no driver found</p> <h3>int rte_cryptodev_sym_session_set_user_data (void * sess, void * data, uint16_t size)</h3>
<p>Store user data in a session.</p>

<p><b>Parameters</b></p>
<p><i>sess</i> Session pointer allocated by <i>rte_cryptodev_sym_session_create</i>.
<br/>
<i>data</i> Pointer to the user data.
<br/>
<i>size</i> Size of the user data.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>uint64_t rte_cryptodev_sym_session_opaque_data_get (void * sess) [inline], [static]</h3>
<p>Get opaque data from session handle</p>
<p>Definition at line <b>1310</b> of file <b>rte_cryptodev.h</b>.</p> <h3>void rte_cryptodev_sym_session_opaque_data_set (void * sess, uint64_t opaque) [inline], [static]</h3>
<p>Set opaque data in session handle</p>
<p>Definition at line <b>1319</b> of file <b>rte_cryptodev.h</b>.</p> <h3>void * rte_cryptodev_sym_session_get_user_data (void * sess)</h3>
<p>Get user data stored in a session.</p>

<p><b>Parameters</b></p>
<p><i>sess</i> Session pointer allocated by <i>rte_cryptodev_sym_session_create</i>.</p>
<p><b>Returns</b></p> <ul> <li>On success return pointer to user data.</li> <li>On failure returns NULL.</li>
</ul> <h3>int rte_cryptodev_asym_session_set_user_data (void * sess, void * data, uint16_t size)</h3>
<p>Store user data in an asymmetric session.</p>

<p><b>Parameters</b></p>
<p><i>sess</i> Session pointer allocated by <i>rte_cryptodev_asym_session_create</i>.
<br/>
<i>data</i> Pointer to the user data.
<br/>
<i>size</i> Size of the user data.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>-EINVAL if the session pointer is invalid.</li> <li>-ENOMEM if the available user data size is smaller than the size parameter.</li>
</ul> <h3>void * rte_cryptodev_asym_session_get_user_data (void * sess)</h3>
<p>Get user data stored in an asymmetric session.</p>

<p><b>Parameters</b></p>
<p><i>sess</i> Session pointer allocated by <i>rte_cryptodev_asym_session_create</i>.</p>
<p><b>Returns</b></p> <ul> <li>On success return pointer to user data.</li> <li>On failure returns NULL.</li>
</ul> <h3>uint32_t rte_cryptodev_sym_cpu_crypto_process (uint8_t dev_id, void * sess, union <b>rte_crypto_sym_ofs</b> ofs, struct <b>rte_crypto_sym_vec</b> * vec)</h3>
<p>Perform actual crypto processing (encrypt/digest or auth/decrypt) on user provided data.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>sess</i> Cryptodev session structure
<br/>
<i>ofs</i> Start and stop offsets for auth and cipher operations
<br/>
<i>vec</i> Vectorized operation descriptor</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Returns number of successfully processed packets.</dd>
</dl> <h3>int rte_cryptodev_get_raw_dp_ctx_size (uint8_t dev_id)</h3>
<p>Get the size of the raw data-path context buffer.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.</p>
<p><b>Returns</b></p> <ul> <li>If the device supports raw data-path APIs, return the context size.</li> <li>If the device does not support the APIs, return -1.</li>
</ul> <h3>int rte_cryptodev_session_event_mdata_set (uint8_t dev_id, void * sess, enum <b>rte_crypto_op_type</b> op_type, enum <b>rte_crypto_op_sess_type</b> sess_type, void * ev_mdata, uint16_t size)</h3>
<p>Set session event meta data</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>sess</i> Crypto or security session.
<br/>
<i>op_type</i> Operation type.
<br/>
<i>sess_type</i> Session type.
<br/>
<i>ev_mdata</i> Pointer to the event crypto meta data (aka <i>union </i><b>rte_event_crypto_metadata</b><i></i><b>)</b>
<br/>
<i>size</i> Size of ev_mdata.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_cryptodev_configure_raw_dp_ctx (uint8_t dev_id, uint16_t qp_id, struct <b>rte_crypto_raw_dp_ctx</b> * ctx, enum <b>rte_crypto_op_sess_type</b> sess_type, union <b>rte_cryptodev_session_ctx</b> session_ctx, uint8_t is_update)</h3>
<p>Configure raw data-path context data.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>qp_id</i> The index of the queue pair from which to retrieve processed packets. The value must be in the range [0, nb_queue_pair - 1] previously supplied to <b>rte_cryptodev_configure()</b>.
<br/>
<i>ctx</i> The raw data-path context data.
<br/>
<i>sess_type</i> Session type.
<br/>
<i>session_ctx</i> Session context data.
<br/>
<i>is_update</i> Set 0 if it is to initialize the ctx. Set 1 if ctx is initialized and only to update session context data.</p>
<p><b>Returns</b></p> <ul> <li>On success return 0.</li> <li>On failure return negative integer.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL if input parameters are invalid.</dd> 
<dt> •</dt> 
<dd>-ENOTSUP if crypto device does not support raw DP operations with the provided session.</dd>
</dl> <h3>uint32_t rte_cryptodev_raw_enqueue_burst (struct <b>rte_crypto_raw_dp_ctx</b> * ctx, struct <b>rte_crypto_sym_vec</b> * vec, union <b>rte_crypto_sym_ofs</b> ofs, void ** user_data, int * enqueue_status)</h3>
<p>Enqueue a vectorized operation descriptor into the device queue but the driver may or may not start processing until <b>rte_cryptodev_raw_enqueue_done()</b> is called.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> The initialized raw data-path context data.
<br/>
<i>vec</i> Vectorized operation descriptor.
<br/>
<i>ofs</i> Start and stop offsets for auth and cipher operations.
<br/>
<i>user_data</i> The array of user data for dequeue later.
<br/>
<i>enqueue_status</i> Driver written value to specify the enqueue status. Possible values:</p><ul> <li>1: The number of operations returned are enqueued successfully.</li> <li>0: The number of operations returned are cached into the queue but are not processed until <b>rte_cryptodev_raw_enqueue_done()</b> is called.</li> <li>negative integer: Error occurred.</li>
</ul> <p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of operations in the descriptor successfully enqueued or cached into the queue but not enqueued yet, depends on the &quot;enqueue_status&quot; value.</dd>
</dl> <h3>__rte_experimental <b>__rte_always_inline</b> int rte_cryptodev_raw_enqueue (struct <b>rte_crypto_raw_dp_ctx</b> * ctx, struct <b>rte_crypto_vec</b> * data_vec, uint16_t n_data_vecs, union <b>rte_crypto_sym_ofs</b> ofs, struct <b>rte_crypto_va_iova_ptr</b> * iv, struct <b>rte_crypto_va_iova_ptr</b> * digest, struct <b>rte_crypto_va_iova_ptr</b> * aad_or_auth_iv, void * user_data) [static]</h3>
<p>Enqueue single raw data vector into the device queue but the driver may or may not start processing until <b>rte_cryptodev_raw_enqueue_done()</b> is called.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> The initialized raw data-path context data.
<br/>
<i>data_vec</i> The buffer data vector.
<br/>
<i>n_data_vecs</i> Number of buffer data vectors.
<br/>
<i>ofs</i> Start and stop offsets for auth and cipher operations.
<br/>
<i>iv</i> IV virtual and IOVA addresses
<br/>
<i>digest</i> digest virtual and IOVA addresses
<br/>
<i>aad_or_auth_iv</i> AAD or auth IV virtual and IOVA addresses, depends on the algorithm used.
<br/>
<i>user_data</i> The user data.</p>
<p><b>Returns</b></p> <ul> <li>1: The data vector is enqueued successfully.</li> <li>0: The data vector is cached into the queue but is not processed until <b>rte_cryptodev_raw_enqueue_done()</b> is called.</li> <li>negative integer: failure.</li>
</ul> <p>Definition at line <b>1695</b> of file <b>rte_cryptodev.h</b>.</p> <h3>int rte_cryptodev_raw_enqueue_done (struct <b>rte_crypto_raw_dp_ctx</b> * ctx, uint32_t n)</h3>
<p>Start processing all enqueued operations from last <b>rte_cryptodev_configure_raw_dp_ctx()</b> call.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> The initialized raw data-path context data.
<br/>
<i>n</i> The number of operations cached.</p>
<p><b>Returns</b></p> <ul> <li>On success return 0.</li> <li>On failure return negative integer.</li>
</ul> <h3>uint32_t rte_cryptodev_raw_dequeue_burst (struct <b>rte_crypto_raw_dp_ctx</b> * ctx, <b>rte_cryptodev_raw_get_dequeue_count_t</b> get_dequeue_count, uint32_t max_nb_to_dequeue, <b>rte_cryptodev_raw_post_dequeue_t</b> post_dequeue, void ** out_user_data, uint8_t is_user_data_array, uint32_t * n_success, int * dequeue_status)</h3>
<p>Dequeue a burst of symmetric crypto processing.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> The initialized raw data-path context data.
<br/>
<i>get_dequeue_count</i> User provided callback function to obtain dequeue operation count.
<br/>
<i>max_nb_to_dequeue</i> When get_dequeue_count is NULL this value is used to pass the maximum number of operations to be dequeued.
<br/>
<i>post_dequeue</i> User provided callback function to post-process a dequeued operation.
<br/>
<i>out_user_data</i> User data pointer array to be retrieve from device queue. In case of <i>is_user_data_array</i> is set there should be enough room to store all user data.
<br/>
<i>is_user_data_array</i> Set 1 if every dequeued user data will be written into out_user_data array. Set 0 if only the first user data will be written into out_user_data array.
<br/>
<i>n_success</i> Driver written value to specific the total successful operations count.
<br/>
<i>dequeue_status</i> Driver written value to specify the dequeue status. Possible values:</p><ul> <li>1: Successfully dequeued the number of operations returned. The user data previously set during enqueue is stored in the &quot;out_user_data&quot;.</li> <li>0: The number of operations returned are completed and the user data is stored in the &quot;out_user_data&quot;, but they are not freed from the queue until <b>rte_cryptodev_raw_dequeue_done()</b> is called.</li> <li>negative integer: Error occurred.</li>
</ul> <p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of operations dequeued or completed but not freed from the queue, depends on &quot;dequeue_status&quot; value.</dd>
</dl> <h3>__rte_experimental <b>__rte_always_inline</b> void * rte_cryptodev_raw_dequeue (struct <b>rte_crypto_raw_dp_ctx</b> * ctx, int * dequeue_status, enum <b>rte_crypto_op_status</b> * op_status) [static]</h3>
<p>Dequeue a symmetric crypto processing.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> The initialized raw data-path context data.
<br/>
<i>dequeue_status</i> Driver written value to specify the dequeue status. Possible values:</p><ul> <li>1: Successfully dequeued a operation. The user data is returned.</li> <li>0: The first operation in the queue is completed and the user data previously set during enqueue is returned, but it is not freed from the queue until <b>rte_cryptodev_raw_dequeue_done()</b> is called.</li> <li>negative integer: Error occurred.</li>
</ul>
<p><i>op_status</i> Driver written value to specify operation status.</p> <p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The user data pointer retrieved from device queue or NULL if no operation is ready for dequeue.</dd>
</dl> <p>Definition at line <b>1795</b> of file <b>rte_cryptodev.h</b>.</p> <h3>int rte_cryptodev_raw_dequeue_done (struct <b>rte_crypto_raw_dp_ctx</b> * ctx, uint32_t n)</h3>
<p>Inform the queue pair dequeue operations is finished.</p>

<p><b>Parameters</b></p>
<p><i>ctx</i> The initialized raw data-path context data.
<br/>
<i>n</i> The number of operations.</p>
<p><b>Returns</b></p> <ul> <li>On success return 0.</li> <li>On failure return negative integer.</li>
</ul> <h3>struct <b>rte_cryptodev_cb</b> * rte_cryptodev_add_enq_callback (uint8_t dev_id, uint16_t qp_id, <b>rte_cryptodev_callback_fn</b> cb_fn, void * cb_arg)</h3>
<p>Add a user callback for a given crypto device and queue pair which will be called on crypto ops enqueue.</p>

<p>This API configures a function to be called for each burst of crypto ops received on a given crypto device queue pair. The return value is a pointer that can be used later to remove the callback using <b>rte_cryptodev_remove_enq_callback()</b>.</p>

<p>Callbacks registered by application would not survive <b>rte_cryptodev_configure()</b> as it reinitializes the callback list. It is user responsibility to remove all installed callbacks before calling <b>rte_cryptodev_configure()</b> to avoid possible memory leakage. Application is expected to call add API after <b>rte_cryptodev_configure()</b>.</p>

<p>Multiple functions can be registered per queue pair &amp; they are called in the order they were added. The API does not restrict on maximum number of callbacks.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair on which ops are to be enqueued for processing. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_cryptodev_configure</i>.
<br/>
<i>cb_fn</i> The callback function
<br/>
<i>cb_arg</i> A generic pointer parameter which will be passed to each invocation of the callback function on this crypto device and queue pair.</p>
<p><b>Returns</b></p> <ul> <li>NULL on error &amp; rte_errno will contain the error code.</li> <li>On success, a pointer value which can later be used to remove the callback.</li>
</ul> <h3>int rte_cryptodev_remove_enq_callback (uint8_t dev_id, uint16_t qp_id, struct <b>rte_cryptodev_cb</b> * cb)</h3>
<p>Remove a user callback function for given crypto device and queue pair.</p>

<p>This function is used to remove enqueue callbacks that were added to a crypto device queue pair using <b>rte_cryptodev_add_enq_callback()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair on which ops are to be enqueued. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_cryptodev_configure</i>.
<br/>
<i>cb</i> Pointer to user supplied callback created via <b>rte_cryptodev_add_enq_callback()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success. Callback was removed.</li> <li>&lt;0: The dev_id or the qp_id is out of range, or the callback is NULL or not found for the crypto device queue pair.</li>
</ul> <h3>struct <b>rte_cryptodev_cb</b> * rte_cryptodev_add_deq_callback (uint8_t dev_id, uint16_t qp_id, <b>rte_cryptodev_callback_fn</b> cb_fn, void * cb_arg)</h3>
<p>Add a user callback for a given crypto device and queue pair which will be called on crypto ops dequeue.</p>

<p>This API configures a function to be called for each burst of crypto ops received on a given crypto device queue pair. The return value is a pointer that can be used later to remove the callback using <b>rte_cryptodev_remove_deq_callback()</b>.</p>

<p>Callbacks registered by application would not survive <b>rte_cryptodev_configure()</b> as it reinitializes the callback list. It is user responsibility to remove all installed callbacks before calling <b>rte_cryptodev_configure()</b> to avoid possible memory leakage. Application is expected to call add API after <b>rte_cryptodev_configure()</b>.</p>

<p>Multiple functions can be registered per queue pair &amp; they are called in the order they were added. The API does not restrict on maximum number of callbacks.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair on which ops are to be dequeued. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_cryptodev_configure</i>.
<br/>
<i>cb_fn</i> The callback function
<br/>
<i>cb_arg</i> A generic pointer parameter which will be passed to each invocation of the callback function on this crypto device and queue pair.</p>
<p><b>Returns</b></p> <ul> <li>NULL on error &amp; rte_errno will contain the error code.</li> <li>On success, a pointer value which can later be used to remove the callback.</li>
</ul> <h3>int rte_cryptodev_remove_deq_callback (uint8_t dev_id, uint16_t qp_id, struct <b>rte_cryptodev_cb</b> * cb)</h3>
<p>Remove a user callback function for given crypto device and queue pair.</p>

<p>This function is used to remove dequeue callbacks that were added to a crypto device queue pair using <b>rte_cryptodev_add_deq_callback()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair on which ops are to be dequeued. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_cryptodev_configure</i>.
<br/>
<i>cb</i> Pointer to user supplied callback created via <b>rte_cryptodev_add_deq_callback()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success. Callback was removed.</li> <li>&lt;0: The dev_id or the qp_id is out of range, or the callback is NULL or not found for the crypto device queue pair.</li>
</ul> <h3>uint16_t rte_cryptodev_dequeue_burst (uint8_t dev_id, uint16_t qp_id, struct <b>rte_crypto_op</b> ** ops, uint16_t nb_ops) [inline], [static]</h3>
<p>Dequeue a burst of processed crypto operations from a queue on the crypto device. The dequeued operation are stored in <i></i><b>rte_crypto_op</b><i></i><b> structures whose pointers are supplied in the </b><i>ops</i><b> array.</b></p>

<p>The <b>rte_cryptodev_dequeue_burst()</b> function returns the number of ops actually dequeued, which is the number of <i></i><b>rte_crypto_op</b><i></i><b> data structures effectively supplied into the </b><i>ops</i><b> array.</b></p>

<p>A return value equal to <i>nb_ops</i> indicates that the queue contained at least <i>nb_ops</i> operations, and this is likely to signify that other processed operations remain in the devices output queue. Applications implementing a &quot;retrieve as many processed operations as possible&quot; policy can check this specific case and keep invoking the <b>rte_cryptodev_dequeue_burst()</b> function until a value less than <i>nb_ops</i> is returned.</p>

<p>The <b>rte_cryptodev_dequeue_burst()</b> function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The symmetric crypto device identifier
<br/>
<i>qp_id</i> The index of the queue pair from which to retrieve processed packets. The value must be in the range [0, nb_queue_pair - 1] previously supplied to <b>rte_cryptodev_configure()</b>.
<br/>
<i>ops</i> The address of an array of pointers to <i></i><b>rte_crypto_op</b><i></i><b> structures that must be large enough to store </b><i>nb_ops</i><b> pointers in it.</b>
<br/>
<i>nb_ops</i> The maximum number of operations to dequeue.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of operations actually dequeued, which is the number of pointers to <i></i><b>rte_crypto_op</b><i></i><b> structures effectively supplied to the </b><i>ops</i><b> array.</b></dd>
</dl> <p>Definition at line <b>1992</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint16_t rte_cryptodev_enqueue_burst (uint8_t dev_id, uint16_t qp_id, struct <b>rte_crypto_op</b> ** ops, uint16_t nb_ops) [inline], [static]</h3>
<p>Enqueue a burst of operations for processing on a crypto device.</p>

<p>The <b>rte_cryptodev_enqueue_burst()</b> function is invoked to place crypto operations on the queue <i>qp_id</i> of the device designated by its <i>dev_id</i>.</p>

<p>The <i>nb_ops</i> parameter is the number of operations to process which are supplied in the <i>ops</i> array of <i></i><b>rte_crypto_op</b><i></i><b> structures.</b></p>

<p>The <b>rte_cryptodev_enqueue_burst()</b> function returns the number of operations it actually enqueued for processing. A return value equal to <i>nb_ops</i> means that all packets have been enqueued.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair which packets are to be enqueued for processing. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_cryptodev_configure</i>.
<br/>
<i>ops</i> The address of an array of <i>nb_ops</i> pointers to <i></i><b>rte_crypto_op</b><i></i><b> structures which contain the crypto operations to be processed.</b>
<br/>
<i>nb_ops</i> The number of operations to process.</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued on the crypto device. The return value can be less than the value of the <i>nb_ops</i> parameter when the crypto devices queue is full or if invalid parameters are specified in a <i></i><b>rte_crypto_op</b><i></i><b>.</b></p>
<p>Definition at line <b>2064</b> of file <b>rte_cryptodev.h</b>.</p> <h3>__rte_experimental int rte_cryptodev_qp_depth_used (uint8_t dev_id, uint16_t qp_id) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Get the number of used descriptors or depth of a cryptodev queue pair.</p>

<p>This function retrieves the number of used descriptors in a crypto queue. Applications can use this API in the fast path to inspect QP occupancy and take appropriate action.</p>

<p>Since it is a fast-path function, no check is performed on dev_id and qp_id. Caller must therefore ensure that the device is enabled and queue pair is setup.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair for which used descriptor count is to be retrieved. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_cryptodev_configure</i>.</p>
<p><b>Returns</b></p>
<p>The number of used descriptors on the specified queue pair, or:</p><dl> 
<dt>•</dt> 
<dd>(-ENOTSUP) if the device does not support this function.</dd>
</dl> <p>Definition at line <b>2127</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
