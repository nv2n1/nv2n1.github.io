---
title: "EVP_MD_gettable_ctx_params(3)"
name: "evp_md_gettable_ctx_params"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_md_gettable_ctx_params/"
description: "EVP_MD_fetch, EVP_MD_up_ref, EVP_MD_free, EVP_MD_get_params, EVP_MD_gettable_params, EVP_MD_CTX_new, EVP_MD_CTX_reset, EVP_MD_CTX_free, EVP_MD_CTX_dup, EVP_MD_CTX_copy, EVP_MD_CTX_copy_ex, EVP_MD_CTX_ctrl, EVP_MD_CTX_set_params, EVP_MD_CTX_get_params, EVP_MD_settable_ctx_params, EVP_MD_gettable_ctx_params, EVP_MD_CTX_settable_params, EVP_MD_CTX_gettable_params, EVP_MD_CTX_set_flags, EVP_MD_CTX_clear_flags, EVP_MD_CTX_test_flags, EVP_Q_digest, EVP_Digest, EVP_DigestInit_ex2, EVP_DigestInit_ex, EVP_DigestInit, EVP_DigestUpdate, EVP_DigestFinal_ex, EVP_DigestFinalXOF, EVP_DigestFinal, EVP_DigestSqueeze, EVP_MD_CTX_serialize, EVP_MD_CTX_deserialize, EVP_MD_is_a, EVP_MD_get0_name, EVP_MD_get0_description, EVP_MD_names_do_all, EVP_MD_get0_provider, EVP_MD_get_type, EVP_MD_get_pkey_type, EVP_MD_get_size, EVP_MD_get_block_size, EVP_MD_get_flags, EVP_MD_CTX_get0_name, EVP_MD_CTX_md, EVP_MD_CTX_get0_md, EVP_MD_CTX_get1_md, EVP_MD_CTX_get_type, EVP_MD_CTX_get_size_ex, EVP_MD_CTX_get_block_size, EVP_MD_CTX_get0_md_data, EVP_md_null, EVP_get_digestbyname, EVP_get_digestbynid, EVP_get_digestbyobj, EVP_MD_CTX_get_pkey_ctx, EVP_MD_CTX_set_pkey_ctx, EVP_MD_do_all_provided, EVP_MD_type, EVP_MD_nid, EVP_MD_name, EVP_MD_pkey_type, EVP_MD_size, EVP_MD_block_size, EVP_MD_flags, EVP_MD_xof, EVP_MD_CTX_size, EVP_MD_CTX_get_size, EVP_MD_CTX_block_size, EVP_MD_CTX_type, EVP_MD_CTX_pkey_ctx, EVP_MD_CTX_md_data – EVP digest routines"
---

<p>EVP_MD_fetch, EVP_MD_up_ref, EVP_MD_free, EVP_MD_get_params, EVP_MD_gettable_params, EVP_MD_CTX_new, EVP_MD_CTX_reset, EVP_MD_CTX_free, EVP_MD_CTX_dup, EVP_MD_CTX_copy, EVP_MD_CTX_copy_ex, EVP_MD_CTX_ctrl, EVP_MD_CTX_set_params, EVP_MD_CTX_get_params, EVP_MD_settable_ctx_params, EVP_MD_gettable_ctx_params, EVP_MD_CTX_settable_params, EVP_MD_CTX_gettable_params, EVP_MD_CTX_set_flags, EVP_MD_CTX_clear_flags, EVP_MD_CTX_test_flags, EVP_Q_digest, EVP_Digest, EVP_DigestInit_ex2, EVP_DigestInit_ex, EVP_DigestInit, EVP_DigestUpdate, EVP_DigestFinal_ex, EVP_DigestFinalXOF, EVP_DigestFinal, EVP_DigestSqueeze, EVP_MD_CTX_serialize, EVP_MD_CTX_deserialize, EVP_MD_is_a, EVP_MD_get0_name, EVP_MD_get0_description, EVP_MD_names_do_all, EVP_MD_get0_provider, EVP_MD_get_type, EVP_MD_get_pkey_type, EVP_MD_get_size, EVP_MD_get_block_size, EVP_MD_get_flags, EVP_MD_CTX_get0_name, EVP_MD_CTX_md, EVP_MD_CTX_get0_md, EVP_MD_CTX_get1_md, EVP_MD_CTX_get_type, EVP_MD_CTX_get_size_ex, EVP_MD_CTX_get_block_size, EVP_MD_CTX_get0_md_data, EVP_md_null, EVP_get_digestbyname, EVP_get_digestbynid, EVP_get_digestbyobj, EVP_MD_CTX_get_pkey_ctx, EVP_MD_CTX_set_pkey_ctx, EVP_MD_do_all_provided, EVP_MD_type, EVP_MD_nid, EVP_MD_name, EVP_MD_pkey_type, EVP_MD_size, EVP_MD_block_size, EVP_MD_flags, EVP_MD_xof, EVP_MD_CTX_size, EVP_MD_CTX_get_size, EVP_MD_CTX_block_size, EVP_MD_CTX_type, EVP_MD_CTX_pkey_ctx, EVP_MD_CTX_md_data - EVP digest routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 EVP_MD *EVP_MD_fetch(OSSL_LIB_CTX *ctx, const char *algorithm,
                      const char *properties);
 int EVP_MD_up_ref(EVP_MD *md);
 void EVP_MD_free(EVP_MD *md);
 int EVP_MD_get_params(const EVP_MD *digest, OSSL_PARAM params[]);
 const OSSL_PARAM *EVP_MD_gettable_params(const EVP_MD *digest);
 EVP_MD_CTX *EVP_MD_CTX_new(void);
 int EVP_MD_CTX_reset(EVP_MD_CTX *ctx);
 void EVP_MD_CTX_free(EVP_MD_CTX *ctx);
 void EVP_MD_CTX_ctrl(EVP_MD_CTX *ctx, int cmd, int p1, void* p2);
 int EVP_MD_CTX_get_params(EVP_MD_CTX *ctx, OSSL_PARAM params[]);
 int EVP_MD_CTX_set_params(EVP_MD_CTX *ctx, const OSSL_PARAM params[]);
 const OSSL_PARAM *EVP_MD_settable_ctx_params(const EVP_MD *md);
 const OSSL_PARAM *EVP_MD_gettable_ctx_params(const EVP_MD *md);
 const OSSL_PARAM *EVP_MD_CTX_settable_params(EVP_MD_CTX *ctx);
 const OSSL_PARAM *EVP_MD_CTX_gettable_params(EVP_MD_CTX *ctx);
 void EVP_MD_CTX_set_flags(EVP_MD_CTX *ctx, int flags);
 void EVP_MD_CTX_clear_flags(EVP_MD_CTX *ctx, int flags);
 int EVP_MD_CTX_test_flags(const EVP_MD_CTX *ctx, int flags);
 int EVP_Q_digest(OSSL_LIB_CTX *libctx, const char *name, const char *propq,
                  const void *data, size_t datalen,
                  unsigned char *md, size_t *mdlen);
 int EVP_Digest(const void *data, size_t count, unsigned char *md,
                unsigned int *size, const EVP_MD *type, ENGINE *impl);
 int EVP_DigestInit_ex2(EVP_MD_CTX *ctx, const EVP_MD *type,
                        const OSSL_PARAM params[]);
 int EVP_DigestInit_ex(EVP_MD_CTX *ctx, const EVP_MD *type, ENGINE *impl);
 int EVP_DigestUpdate(EVP_MD_CTX *ctx, const void *d, size_t cnt);
 int EVP_DigestFinal_ex(EVP_MD_CTX *ctx, unsigned char *md, unsigned int *s);
 int EVP_DigestFinalXOF(EVP_MD_CTX *ctx, unsigned char *out, size_t outlen);
 int EVP_DigestSqueeze(EVP_MD_CTX *ctx, unsigned char *out, size_t outlen);
 int EVP_MD_CTX_serialize(EVP_MD_CTX *ctx, unsigned char *out, size_t *outlen);
 int EVP_MD_CTX_deserialize(EVP_MD_CTX *ctx, const unsigned char *in, size_t inlen);
 EVP_MD_CTX *EVP_MD_CTX_dup(const EVP_MD_CTX *in);
 int EVP_MD_CTX_copy_ex(EVP_MD_CTX *out, const EVP_MD_CTX *in);
 int EVP_DigestInit(EVP_MD_CTX *ctx, const EVP_MD *type);
 int EVP_DigestFinal(EVP_MD_CTX *ctx, unsigned char *md, unsigned int *s);
 int EVP_MD_CTX_copy(EVP_MD_CTX *out, EVP_MD_CTX *in);
 const char *EVP_MD_get0_name(const EVP_MD *md);
 const char *EVP_MD_get0_description(const EVP_MD *md);
 int EVP_MD_is_a(const EVP_MD *md, const char *name);
 int EVP_MD_names_do_all(const EVP_MD *md,
                         void (*fn)(const char *name, void *data),
                         void *data);
 const OSSL_PROVIDER *EVP_MD_get0_provider(const EVP_MD *md);
 int EVP_MD_get_type(const EVP_MD *md);
 int EVP_MD_get_pkey_type(const EVP_MD *md);
 int EVP_MD_get_size(const EVP_MD *md);
 int EVP_MD_get_block_size(const EVP_MD *md);
 unsigned long EVP_MD_get_flags(const EVP_MD *md);
 int EVP_MD_xof(const EVP_MD *md);
 const EVP_MD *EVP_MD_CTX_get0_md(const EVP_MD_CTX *ctx);
 EVP_MD *EVP_MD_CTX_get1_md(EVP_MD_CTX *ctx);
 const char *EVP_MD_CTX_get0_name(const EVP_MD_CTX *ctx);
 int EVP_MD_CTX_get_size_ex(const EVP_MD_CTX *ctx);
 int EVP_MD_CTX_get_block_size(const EVP_MD_CTX *ctx);
 int EVP_MD_CTX_get_type(const EVP_MD_CTX *ctx);
 const EVP_MD *EVP_md_null(void);
 const EVP_MD *EVP_get_digestbyname(const char *name);
 const EVP_MD *EVP_get_digestbynid(int type);
 const EVP_MD *EVP_get_digestbyobj(const ASN1_OBJECT *o);
 EVP_PKEY_CTX *EVP_MD_CTX_get_pkey_ctx(const EVP_MD_CTX *ctx);
 void EVP_MD_CTX_set_pkey_ctx(EVP_MD_CTX *ctx, EVP_PKEY_CTX *pctx);
 void EVP_MD_do_all_provided(OSSL_LIB_CTX *libctx,
                             void (*fn)(EVP_MD *mac, void *arg),
                             void *arg);
 #define EVP_MD_type EVP_MD_get_type
 #define EVP_MD_nid EVP_MD_get_type
 #define EVP_MD_name EVP_MD_get0_name
 #define EVP_MD_pkey_type EVP_MD_get_pkey_type
 #define EVP_MD_size EVP_MD_get_size
 #define EVP_MD_block_size EVP_MD_get_block_size
 #define EVP_MD_flags EVP_MD_get_flags
 #define EVP_MD_CTX_get_size EVP_MD_CTX_get_size_ex
 #define EVP_MD_CTX_size EVP_MD_CTX_get_size_ex
 #define EVP_MD_CTX_block_size EVP_MD_CTX_get_block_size
 #define EVP_MD_CTX_type EVP_MD_CTX_get_type
 #define EVP_MD_CTX_pkey_ctx EVP_MD_CTX_get_pkey_ctx</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> const EVP_MD *EVP_MD_CTX_md(const EVP_MD_CTX *ctx);</code></pre><p>The following functions have been deprecated since OpenSSL 4.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void *EVP_MD_CTX_get0_md_data(const EVP_MD_CTX *ctx);
 #define EVP_MD_CTX_md_data EVP_MD_CTX_get0_md_data</code></pre><h2>DESCRIPTION</h2>
<p>The EVP digest routines are a high-level interface to message digests, and Extendable Output Functions (XOF).</p>
<p>The <b>EVP_MD</b> type is a structure for digest method implementation.</p>
<p>Each Message digest algorithm (such as SHA256) produces a fixed size output length which is returned when <b>EVP_DigestFinal_ex()</b> is called. Extendable Output Functions (XOF) such as SHAKE256 have a variable sized output length <i>outlen</i> which can be used with either <b>EVP_DigestFinalXOF()</b> or <b>EVP_DigestSqueeze()</b>. <b>EVP_DigestFinal_ex()</b> may also be used for XOF algorithms, but for XOF algorithms that do not have a default size the &quot;xoflen&quot; must be set beforehand (See &quot;PARAMETERS&quot;). Note that <b>EVP_MD_get_size()</b> and <b>EVP_MD_CTX_get_size_ex()</b> behave differently for an XOF.</p>
<dl> 
<dt><b>EVP_MD_fetch()</b></dt> 
<dd>Fetches the digest implementation for the given <i>algorithm</i> from any provider offering it, within the criteria given by the <i>properties</i>. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for further information. <p>The returned value must eventually be freed with <b>EVP_MD_free()</b>.</p> <p>Fetched <b>EVP_MD</b> structures are reference counted.</p> </dd> 
<dt><b>EVP_MD_up_ref()</b></dt> 
<dd>Increments the reference count for an <b>EVP_MD</b> structure.</dd> 
<dt><b>EVP_MD_free()</b></dt> 
<dd>Decrements the reference count for the fetched <b>EVP_MD</b> structure. If the reference count drops to 0 then the structure is freed. If the argument is NULL, nothing is done.</dd> 
<dt><b>EVP_MD_CTX_new()</b></dt> 
<dd>Allocates and returns a digest context.</dd> 
<dt><b>EVP_MD_CTX_reset()</b></dt> 
<dd>Resets the digest context <i>ctx</i>. This can be used to reuse an already existing context.</dd> 
<dt><b>EVP_MD_CTX_free()</b></dt> 
<dd>Cleans up digest context <i>ctx</i> and frees up the space allocated to it. If the argument is NULL, nothing is done.</dd> 
<dt><b>EVP_MD_CTX_ctrl()</b></dt> 
<dd><i>This is a legacy method. </i><b><i>EVP_MD_CTX_set_params()</i></b><i> and </i><b><i>EVP_MD_CTX_get_params()</i></b><i></i> <i>is the mechanism that should be used to set and get parameters that are used by</i> <i>providers.</i> <p>Performs digest-specific control actions on context <i>ctx</i>. The control command is indicated in <i>cmd</i> and any additional arguments in <i>p1</i> and <i>p2</i>. <b>EVP_MD_CTX_ctrl()</b> must be called after <b>EVP_DigestInit_ex2()</b>. Other restrictions may apply depending on the control type and digest implementation.</p> <p>If this function happens to be used with a fetched <b>EVP_MD</b>, it will translate the controls that are known to OpenSSL into <b>OSSL_PARAM</b>(3) parameters with keys defined by OpenSSL and call <b>EVP_MD_CTX_get_params()</b> or <b>EVP_MD_CTX_set_params()</b> as is appropriate for each control command.</p> <p>See &quot;CONTROLS&quot; below for more information, including what translations are being done.</p> </dd> 
<dt><b>EVP_MD_get_params()</b></dt> 
<dd>Retrieves the requested list of <i>params</i> from a MD <i>md</i>. See &quot;PARAMETERS&quot; below for more information.</dd> 
<dt><b>EVP_MD_CTX_get_params()</b></dt> 
<dd>Retrieves the requested list of <i>params</i> from a MD context <i>ctx</i>. See &quot;PARAMETERS&quot; below for more information.</dd> 
<dt><b>EVP_MD_CTX_set_params()</b></dt> 
<dd>Sets the list of <i>params</i> into a MD context <i>ctx</i>. See &quot;PARAMETERS&quot; below for more information.</dd> 
<dt><b>EVP_MD_gettable_params()</b></dt> 
<dd>Get a constant <b>OSSL_PARAM</b>(3) array that describes the retrievable parameters that can be used with <b>EVP_MD_get_params()</b>.</dd> 
<dt><b>EVP_MD_gettable_ctx_params()</b>, <b>EVP_MD_CTX_gettable_params()</b></dt> 
<dd>Get a constant <b>OSSL_PARAM</b>(3) array that describes the retrievable parameters that can be used with <b>EVP_MD_CTX_get_params()</b>. <b>EVP_MD_gettable_ctx_params()</b> returns the parameters that can be retrieved from the algorithm, whereas <b>EVP_MD_CTX_gettable_params()</b> returns the parameters that can be retrieved in the context's current state.</dd> 
<dt><b>EVP_MD_settable_ctx_params()</b>, <b>EVP_MD_CTX_settable_params()</b></dt> 
<dd>Get a constant <b>OSSL_PARAM</b>(3) array that describes the settable parameters that can be used with <b>EVP_MD_CTX_set_params()</b>. <b>EVP_MD_settable_ctx_params()</b> returns the parameters that can be set from the algorithm, whereas <b>EVP_MD_CTX_settable_params()</b> returns the parameters that can be set in the context's current state.</dd> 
<dt><b>EVP_MD_CTX_set_flags()</b>, <b>EVP_MD_CTX_clear_flags()</b>, <b>EVP_MD_CTX_test_flags()</b></dt> 
<dd>Sets, clears and tests <i>ctx</i> flags. See &quot;FLAGS&quot; below for more information.</dd> 
<dt><b>EVP_Q_digest()</b> is a quick one-shot digest function.</dt> 
<dd>It hashes <i>datalen</i> bytes of data at <i>data</i> using the digest algorithm <i>name</i>, which is fetched using the optional <i>libctx</i> and <i>propq</i> parameters. The digest value is placed in <i>md</i> and its length is written at <i>mdlen</i> if the pointer is not NULL. At most <b>EVP_MAX_MD_SIZE</b> bytes will be written.</dd> 
<dt><b>EVP_Digest()</b></dt> 
<dd>A wrapper around the <b>EVP_DigestInit_ex()</b>, <b>EVP_DigestUpdate()</b> and <b>EVP_DigestFinal_ex()</b> functions. Hashes <i>count</i> bytes of data at <i>data</i>. The digest value is placed in <i>md</i> and its length is written at <i>size</i> if the pointer is not NULL. At most <b>EVP_MAX_MD_SIZE</b> bytes will be written. <i>impl</i> <b>must</b> be NULL and the default implementation of digest <i>type</i> is used.</dd> 
<dt><b>EVP_DigestInit_ex2()</b></dt> 
<dd>Sets up digest context <i>ctx</i> to use a digest <i>type</i>. <i>type</i> is typically supplied by a function such as <b>EVP_sha1()</b>, or a value explicitly fetched with <b>EVP_MD_fetch()</b>. <i>ctx</i> <b>MUST NOT</b> be NULL. <p>The parameters <b>params</b> are set on the context after initialisation.</p> <p>The <i>type</i> parameter can be NULL if <i>ctx</i> has been already initialized with another <b>EVP_DigestInit_ex()</b> call and has not been reset with <b>EVP_MD_CTX_reset()</b>.</p> </dd> 
<dt><b>EVP_DigestInit_ex()</b></dt> 
<dd>Sets up digest context <i>ctx</i> to use a digest <i>type</i>. <i>type</i> is typically supplied by a function such as <b>EVP_sha1()</b>, or a value explicitly fetched with <b>EVP_MD_fetch()</b>. <p>If <i>impl</i> is non-NULL, its implementation of the digest <i>type</i> is used if there is one, and if not, the default implementation is used.</p> <p>The <i>type</i> parameter can be NULL if <i>ctx</i> has been already initialized with another <b>EVP_DigestInit_ex()</b> call and has not been reset with <b>EVP_MD_CTX_reset()</b>.</p> </dd> 
<dt><b>EVP_DigestUpdate()</b></dt> 
<dd>Hashes <i>cnt</i> bytes of data at <i>d</i> into the digest context <i>ctx</i>. This function can be called several times on the same <i>ctx</i> to hash additional data.</dd> 
<dt><b>EVP_DigestFinal_ex()</b></dt> 
<dd>Retrieves the digest value from <i>ctx</i> and places it in <i>md</i>. If the <i>s</i> parameter is not NULL then the number of bytes of data written (i.e. the length of the digest) will be written to the integer at <i>s</i>, at most <b>EVP_MAX_MD_SIZE</b> bytes will be written unless the digest implementation allows changing the digest size and it is set to a larger value by the application. After calling <b>EVP_DigestFinal_ex()</b> no additional calls to <b>EVP_DigestUpdate()</b> can be made, but <b>EVP_DigestInit_ex2()</b> can be called to initialize a new digest operation. <i>ctx</i> <b>MUST NOT</b> be NULL.</dd> 
<dt><b>EVP_DigestFinalXOF()</b></dt> 
<dd>Interfaces to extendable-output functions, XOFs, such as SHAKE128 and SHAKE256. It retrieves the digest value from <i>ctx</i> and places it in <i>outlen</i>-sized <i>out</i>. After calling this function no additional calls to <b>EVP_DigestUpdate()</b> can be made, but <b>EVP_DigestInit_ex2()</b> can be called to initialize a new operation. <b>EVP_DigestFinalXOF()</b> may only be called once</dd> 
<dt><b>EVP_DigestSqueeze()</b></dt> 
<dd>Similar to <b>EVP_DigestFinalXOF()</b> but allows multiple calls to be made to squeeze variable length output data. <b>EVP_DigestFinalXOF()</b> should not be called after this.</dd> 
<dt><b>EVP_MD_CTX_serialize()</b> and <b>EVP_MD_CTX_deserialize()</b></dt> 
<dd><b>EVP_MD_CTX_serialize()</b> serializes the state of the digest context <i>ctx</i> and stores it in <i>out</i>, unless <i>out</i> is NULL. Otherwise the maximum necessary size of the output buffer is written to the <i>outlen</i> parameter. If <i>out</i> is not NULL then before the call the <i>outlen</i> parameter must contain the length of the <i>out</i> buffer. If the call is successful the data is written to <i>out</i> and the amount of data written to <i>outlen</i>. <p><b>EVP_MD_CTX_deserialize()</b> deserializes the data from <i>in</i> of size <i>inlen</i> into the digest context <i>ctx</i>.</p> <p>These functions do not guarantee importability of state exported by a different OpenSSL version and does not guarantee interoperability between different providers. Some providers may not allow export/import across process boundaries.</p> <p>NOTE: Applications must guarantee that only trusted data is used during deserialization. The deserialization operation is not built to address adversarial data compromise, and only basic checks to protect from simple mistakes are implemented.</p> </dd> 
<dt><b>EVP_MD_CTX_dup()</b></dt> 
<dd>Can be used to duplicate the message digest state from <i>in</i>. This is useful to avoid multiple <b>EVP_MD_fetch()</b> calls or if large amounts of data are to be hashed which only differ in the last few bytes.</dd> 
<dt><b>EVP_MD_CTX_copy_ex()</b></dt> 
<dd>Can be used to copy the message digest state from <i>in</i> to <i>out</i>. This is useful if large amounts of data are to be hashed which only differ in the last few bytes.</dd> 
<dt><b>EVP_DigestInit()</b></dt> 
<dd>Behaves in the same way as <b>EVP_DigestInit_ex2()</b> except it doesn't set any parameters and calls <b>EVP_MD_CTX_reset()</b> so it cannot be used with an <i>type</i> of NULL.</dd> 
<dt><b>EVP_DigestFinal()</b></dt> 
<dd>Similar to <b>EVP_DigestFinal_ex()</b> except after computing the digest the digest context <i>ctx</i> is automatically cleaned up with <b>EVP_MD_CTX_reset()</b>.</dd> 
<dt><b>EVP_MD_CTX_copy()</b></dt> 
<dd>Similar to <b>EVP_MD_CTX_copy_ex()</b> except the destination <i>out</i> does not have to be initialized.</dd> 
<dt><b>EVP_MD_is_a()</b></dt> 
<dd>Returns 1 if <i>md</i> is an implementation of an algorithm that's identifiable with <i>name</i>, otherwise 0. <p>If <i>md</i> is a legacy digest (it's the return value from the likes of <b>EVP_sha256()</b> rather than the result of an <b>EVP_MD_fetch()</b>), only cipher names registered with the default library context (see <b>OSSL_LIB_CTX</b>(3)) will be considered.</p> </dd> 
<dt><b>EVP_MD_xof()</b></dt> 
<dd>Returns 1 if <i>md</i> is an Extendable-output Function (XOF) otherwise it returns 0. SHAKE128, SHAKE256, CSHAKE128 and CSHAKE256 are XOF functions. It returns 0 for BLAKE2B algorithms.</dd> 
<dt><b>EVP_MD_get0_name()</b>, <b>EVP_MD_CTX_get0_name()</b></dt> 
<dd>Return the name of the given message digest. For fetched message digests with multiple names, only one of them is returned; it's recommended to use <b>EVP_MD_names_do_all()</b> instead.</dd> 
<dt><b>EVP_MD_names_do_all()</b></dt> 
<dd>Traverses all names for the <i>md</i>, and calls <i>fn</i> with each name and <i>data</i>. This is only useful with fetched <b>EVP_MD</b>s.</dd> 
<dt><b>EVP_MD_get0_description()</b></dt> 
<dd>Returns a description of the digest, meant for display and human consumption. The description is at the discretion of the digest implementation.</dd> 
<dt><b>EVP_MD_get0_provider()</b></dt> 
<dd>Returns an <b>OSSL_PROVIDER</b> pointer to the provider that implements the given <b>EVP_MD</b>.</dd> 
<dt><b>EVP_MD_get_size()</b></dt> 
<dd>Return the size of the message digest when passed an <b>EVP_MD</b>, i.e. the size of the hash. A negative value or 0 can occur for invalid size. For an XOF with no default size this returns 0.</dd> 
<dt><b>EVP_MD_CTX_get_size_ex()</b>, <b>EVP_MD_CTX_get_size()</b></dt> 
<dd>For a normal digest this is the same as <b>EVP_MD_get_size()</b>. For an XOF this returns the &quot;xoflen&quot; if it has been set, otherwise it returns 0.</dd> 
<dt><b>EVP_MD_get_block_size()</b>, <b>EVP_MD_CTX_get_block_size()</b></dt> 
<dd>Return the block size of the message digest when passed an <b>EVP_MD</b> or an <b>EVP_MD_CTX</b> structure.</dd> 
<dt><b>EVP_MD_get_type()</b>, <b>EVP_MD_CTX_get_type()</b></dt> 
<dd>Return the NID of the OBJECT IDENTIFIER representing the given message digest when passed an <b>EVP_MD</b> structure. For example, &quot;EVP_MD_get_type(EVP_sha1())&quot; returns <b>NID_sha1</b>. This function is normally used when setting ASN1 OIDs.</dd> 
<dt><b>EVP_MD_CTX_get0_md_data()</b></dt> 
<dd>This function is deprecated and exists for legacy backward compatibility reasons and always returns NULL.</dd> 
<dt><b>EVP_MD_CTX_get0_md()</b>, <b>EVP_MD_CTX_get1_md()</b></dt> 
<dd><b>EVP_MD_CTX_get0_md()</b> returns the <b>EVP_MD</b> structure corresponding to the passed <b>EVP_MD_CTX</b>. This will be the same <b>EVP_MD</b> object originally passed to <b>EVP_DigestInit_ex2()</b> (or other similar function) when the EVP_MD_CTX was first initialised. Note that where explicit fetch is in use (see <b>EVP_MD_fetch</b>(3)) the value returned from this function will not have its reference count incremented and therefore it should not be used after the EVP_MD_CTX is freed. <b>EVP_MD_CTX_get1_md()</b> is the same except the ownership is passed to the caller and is from the passed <b>EVP_MD_CTX</b>.</dd> 
<dt><b>EVP_MD_get_flags()</b></dt> 
<dd>Returns the <i>md</i> flags. Note that these are different from the <b>EVP_MD_CTX</b> ones. See the &quot;flags&quot; parameter as documented in <b>EVP_MD-common</b>(7) for a description of the available flags.</dd> 
<dt><b>EVP_MD_get_pkey_type()</b></dt> 
<dd>Returns the NID of the public key signing algorithm associated with this digest. For example <b>EVP_sha1()</b> is associated with RSA so this will return <b>NID_sha1WithRSAEncryption</b>. Since digests and signature algorithms are no longer linked this function is only retained for compatibility reasons.</dd> 
<dt><b>EVP_md_null()</b></dt> 
<dd>A &quot;null&quot; message digest that does nothing: i.e. the hash it returns is of zero length.</dd> 
<dt><b>EVP_get_digestbyname()</b>, <b>EVP_get_digestbynid()</b>, <b>EVP_get_digestbyobj()</b></dt> 
<dd>Returns an <b>EVP_MD</b> structure when passed a digest name, a digest <b>NID</b> or an <b>ASN1_OBJECT</b> structure respectively. <p>The <b>EVP_get_digestbyname()</b> function is present for backwards compatibility with OpenSSL prior to version 3 and is different to the <b>EVP_MD_fetch()</b> function since it does not attempt to &quot;fetch&quot; an implementation of the cipher. Additionally, it only knows about digests that are built-in to OpenSSL and have an associated NID. Similarly <b>EVP_get_digestbynid()</b> and <b>EVP_get_digestbyobj()</b> also return objects without an associated implementation.</p> <p>When the digest objects returned by these functions are used (such as in a call to <b>EVP_DigestInit_ex()</b>) an implementation of the digest will be implicitly fetched from the loaded providers. This fetch could fail if no suitable implementation is available. Use <b>EVP_MD_fetch()</b> instead to explicitly fetch the algorithm and an associated implementation from a provider.</p> <p>See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for more information about fetching.</p> <p>The digest objects returned from these functions do not need to be freed with <b>EVP_MD_free()</b>.</p> </dd> 
<dt><b>EVP_MD_CTX_get_pkey_ctx()</b></dt> 
<dd>Returns the <b>EVP_PKEY_CTX</b> assigned to <i>ctx</i>. The returned pointer should not be freed by the caller.</dd> 
<dt><b>EVP_MD_CTX_set_pkey_ctx()</b></dt> 
<dd>Assigns an <b>EVP_PKEY_CTX</b> to <b>EVP_MD_CTX</b>. This is usually used to provide a customized <b>EVP_PKEY_CTX</b> to <b>EVP_DigestSignInit</b>(3) or <b>EVP_DigestVerifyInit</b>(3). The <i>pctx</i> passed to this function should be freed by the caller. A NULL <i>pctx</i> pointer is also allowed to clear the <b>EVP_PKEY_CTX</b> assigned to <i>ctx</i>. In such case, freeing the cleared <b>EVP_PKEY_CTX</b> or not depends on how the <b>EVP_PKEY_CTX</b> is created.</dd> 
<dt><b>EVP_MD_do_all_provided()</b></dt> 
<dd>Traverses all messages digests implemented by all activated providers in the given library context <i>libctx</i>, and for each of the implementations, calls the given function <i>fn</i> with the implementation method and the given <i>arg</i> as argument.</dd>
</dl> <h2>PARAMETERS</h2>
<p>See <b>OSSL_PARAM</b>(3) for information about passing parameters.</p>
<p><b>EVP_MD_CTX_set_params()</b> and <b>EVP_MD_CTX_get_params()</b> can be used with the following OSSL_PARAM keys:</p>
<dl> 
<dt>&quot;xoflen&quot; (<b>OSSL_DIGEST_PARAM_XOFLEN</b>) &lt;unsigned integer&gt;</dt> 
<dd>Sets or gets the digest length for extendable output functions. The value should not exceed what can be given using a <b>size_t</b>. It may be used by SHAKE-128, CSHAKE-128, SHAKE-256 and CSHAKE-256, to set the output length used by <b>EVP_DigestFinal_ex()</b> and <b>EVP_DigestFinal()</b>.</dd> 
<dt>&quot;size&quot; (<b>OSSL_DIGEST_PARAM_SIZE</b>) &lt;unsigned integer&gt;</dt> 
<dd>Sets or gets a fixed digest length. The value should not exceed what can be given using a <b>size_t</b>. It may be used by BLAKE2B-512 to set the output length used by <b>EVP_DigestFinal_ex()</b> and <b>EVP_DigestFinal()</b>.</dd>
</dl>
<p><b>EVP_MD_CTX_set_params()</b> can be used with the following OSSL_PARAM keys:</p>
<dl> 
<dt>&quot;pad-type&quot; (<b>OSSL_DIGEST_PARAM_PAD_TYPE</b>) &lt;unsigned integer&gt;</dt> 
<dd>Sets the padding type. It is used by the MDC2 algorithm.</dd> 
<dt>&quot;function-name&quot; (<b>OSSL_DIGEST_PARAM_FUNCTION_NAME</b>)&lt;UTF8 string&gt;</dt> 
<dd>Sets the function name string. It is used by <b>EVP_MD-CSHAKE</b>(7).</dd> 
<dt>&quot;customization&quot; (<b>OSSL_DIGEST_PARAM_CUSTOMIZATION</b>)&lt;UTF8 string&gt;</dt> 
<dd>Sets a customisation string. It is used by <b>EVP_MD-CSHAKE</b>(7).</dd> 
<dt>&quot;properties&quot; (<b>OSSL_DIGEST_PARAM_PROPERTIES</b>)&lt;UTF8 string&gt;</dt> 
<dd>Sets properties to be used when fetching algorithm implementations.</dd>
</dl>
<p><b>EVP_MD_CTX_get_params()</b> can be used with the following OSSL_PARAM keys:</p>
<dl> 
<dt>&quot;micalg&quot; (<b>OSSL_DIGEST_PARAM_MICALG</b>) &lt;UTF8 string&gt;.</dt> 
<dd>Gets the digest Message Integrity Check algorithm string. This is used when creating S/MIME multipart/signed messages, as specified in RFC 3851. It may be used by external providers.</dd>
</dl> <h2>CONTROLS</h2>
<p><b>EVP_MD_CTX_ctrl()</b> can be used to send the following standard controls:</p>
<dl> 
<dt>EVP_MD_CTRL_MICALG</dt> 
<dd>Gets the digest Message Integrity Check algorithm string. This is used when creating S/MIME multipart/signed messages, as specified in RFC 3851. The string value is written to <i>p2</i>. <p>When used with a fetched <b>EVP_MD</b>, <b>EVP_MD_CTX_get_params()</b> gets called with an <b>OSSL_PARAM</b>(3) item with the key &quot;micalg&quot; (<b>OSSL_DIGEST_PARAM_MICALG</b>).</p> </dd> 
<dt>EVP_MD_CTRL_XOF_LEN</dt> 
<dd>This control sets the digest length for extendable output functions to <i>p1</i>. Sending this control directly should not be necessary, the use of <b>EVP_DigestFinalXOF()</b> is preferred. Currently used by SHAKE algorithms. <p>When used with a fetched <b>EVP_MD</b>, <b>EVP_MD_CTX_get_params()</b> gets called with an <b>OSSL_PARAM</b>(3) item with the key &quot;xoflen&quot; (<b>OSSL_DIGEST_PARAM_XOFLEN</b>).</p> </dd>
</dl> <h2>FLAGS</h2>
<p><b>EVP_MD_CTX_set_flags()</b>, <b>EVP_MD_CTX_clear_flags()</b> and <b>EVP_MD_CTX_test_flags()</b> can be used the manipulate and test these <b>EVP_MD_CTX</b> flags:</p>
<dl> 
<dt>EVP_MD_CTX_FLAG_ONESHOT</dt> 
<dd>This flag instructs the digest to optimize for one update only, if possible.</dd> 
<dt>EVP_MD_CTX_FLAG_CLEANED</dt> 
<dd>This flag is for internal use only and <i>must not</i> be used in user code.</dd> 
<dt>EVP_MD_CTX_FLAG_REUSE</dt> 
<dd>This flag is for internal use only and <i>must not</i> be used in user code.</dd> 
<dt>EVP_MD_CTX_FLAG_NO_INIT</dt> 
<dd>This flag instructs <b>EVP_DigestInit()</b> and similar not to initialise the implementation specific data.</dd> 
<dt>EVP_MD_CTX_FLAG_FINALISE</dt> 
<dd>Some functions such as EVP_DigestSign only finalise copies of internal contexts so additional data can be included after the finalisation call. This is inefficient if this functionality is not required, and can be disabled with this flag.</dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>EVP_MD_fetch()</b></dt> 
<dd>Returns a pointer to a <b>EVP_MD</b> for success or NULL for failure.</dd> 
<dt><b>EVP_MD_up_ref()</b></dt> 
<dd>Returns 1 for success or 0 for failure.</dd> 
<dt><b>EVP_Q_digest()</b>, <b>EVP_Digest()</b>, <b>EVP_DigestInit_ex2()</b>, <b>EVP_DigestInit_ex()</b>, <b>EVP_DigestInit()</b>, <b>EVP_DigestUpdate()</b>, <b>EVP_DigestFinal_ex()</b>, <b>EVP_DigestFinalXOF()</b>, <b>EVP_MD_CTX_serialize()</b>, <b>EVP_MD_CTX_deserialize()</b>, and <b>EVP_DigestFinal()</b></dt> 
<dd>return 1 for success and 0 for failure.</dd> 
<dt><b>EVP_MD_CTX_ctrl()</b></dt> 
<dd>Returns 1 if successful or 0 for failure.</dd> 
<dt><b>EVP_MD_CTX_set_params()</b>, <b>EVP_MD_CTX_get_params()</b></dt> 
<dd>Returns 1 if successful or 0 for failure.</dd> 
<dt><b>EVP_MD_CTX_settable_params()</b>, <b>EVP_MD_CTX_gettable_params()</b></dt> 
<dd>Return an array of constant <b>OSSL_PARAM</b>(3)s, or NULL if there is none to get.</dd> 
<dt><b>EVP_MD_CTX_dup()</b></dt> 
<dd>Returns a new EVP_MD_CTX if successful or NULL on failure.</dd> 
<dt><b>EVP_MD_CTX_copy_ex()</b></dt> 
<dd>Returns 1 if successful or 0 for failure.</dd> 
<dt><b>EVP_MD_get_type()</b>, <b>EVP_MD_get_pkey_type()</b></dt> 
<dd>Returns the NID of the corresponding OBJECT IDENTIFIER or NID_undef if none exists.</dd> 
<dt><b>EVP_MD_get_size()</b>, <b>EVP_MD_get_block_size()</b>, <b>EVP_MD_CTX_get_size()</b>, <b>EVP_MD_CTX_get_block_size()</b></dt> 
<dd>Returns the digest or block size in bytes or -1 for failure.</dd> 
<dt><b>EVP_md_null()</b></dt> 
<dd>Returns a pointer to the <b>EVP_MD</b> structure of the &quot;null&quot; message digest.</dd> 
<dt><b>EVP_get_digestbyname()</b>, <b>EVP_get_digestbynid()</b>, <b>EVP_get_digestbyobj()</b></dt> 
<dd>Returns either an <b>EVP_MD</b> structure or NULL if an error occurs.</dd> 
<dt><b>EVP_MD_CTX_set_pkey_ctx()</b></dt> 
<dd>This function has no return value.</dd> 
<dt><b>EVP_MD_names_do_all()</b></dt> 
<dd>Returns 1 if the callback was called for all names. A return value of 0 means that the callback was not called for any names.</dd>
</dl> <h2>NOTES</h2>
<p>The <b>EVP</b> interface to message digests should almost always be used in preference to the low-level interfaces. This is because the code then becomes transparent to the digest used and much more flexible.</p>
<p>New applications should use the SHA-2 (such as <b><a href="/docs/linux/man/3-evp_sha256/">EVP_sha256</a></b>(3)) or the SHA-3 digest algorithms (such as <b>EVP_sha3_512</b>(3)). The other digest algorithms are still in common use.</p>
<p>For most applications the <i>impl</i> parameter to <b>EVP_DigestInit_ex()</b> will be set to NULL to use the default digest implementation.</p>
<p>Ignoring failure returns of <b>EVP_DigestInit_ex()</b>, <b>EVP_DigestInit_ex2()</b>, or <b>EVP_DigestInit()</b> can lead to undefined behavior on subsequent calls updating or finalizing the <b>EVP_MD_CTX</b> such as the <b>EVP_DigestUpdate()</b> or <b>EVP_DigestFinal()</b> functions. The only valid calls on the <b>EVP_MD_CTX</b> when initialization fails are calls that attempt another initialization of the context or release the context.</p>
<p>The functions <b>EVP_DigestInit()</b>, <b>EVP_DigestFinal()</b> and <b>EVP_MD_CTX_copy()</b> are obsolete but are retained to maintain compatibility with existing code. New applications should use <b>EVP_DigestInit_ex()</b>, <b>EVP_DigestFinal_ex()</b> and <b>EVP_MD_CTX_copy_ex()</b> because they can efficiently reuse a digest context instead of initializing and cleaning it up on each call and allow non default implementations of digests to be specified.</p>
<p>If digest contexts are not cleaned up after use, memory leaks will occur.</p>
<p><b>EVP_MD_CTX_get0_name()</b>, <b>EVP_MD_CTX_get_size()</b>, <b>EVP_MD_CTX_get_block_size()</b>, <b>EVP_MD_CTX_get_type()</b>, <b>EVP_get_digestbynid()</b> and <b>EVP_get_digestbyobj()</b> are defined as macros.</p>
<p><b>EVP_MD_CTX_ctrl()</b> sends commands to message digests for additional configuration or control.</p> <h2>EXAMPLES</h2>
<p>This example digests the data &quot;Test Message\n&quot; and &quot;Hello World\n&quot;, using the digest name passed on the command line.</p>

<pre> #include &lt;stdio.h&gt;
 #include &lt;string.h&gt;
 #include &lt;openssl/evp.h&gt;
 int main(int argc, char *argv[])
 {
     EVP_MD_CTX *mdctx;
     const EVP_MD *md;
     char mess1[] = &quot;Test Message\n&quot;;
     char mess2[] = &quot;Hello World\n&quot;;
     unsigned char md_value[EVP_MAX_MD_SIZE];
     unsigned int md_len, i;
     if (argv[1] == NULL) {
         printf(&quot;Usage: mdtest digestname\n&quot;);
         exit(1);
     }
     md = EVP_get_digestbyname(argv[1]);
     if (md == NULL) {
         printf(&quot;Unknown message digest %s\n&quot;, argv[1]);
         exit(1);
     }
     mdctx = EVP_MD_CTX_new();
     if (mdctx == NULL) {
        printf(&quot;Message digest create failed.\n&quot;);
        exit(1);
     }
     if (!EVP_DigestInit_ex2(mdctx, md, NULL)) {
         printf(&quot;Message digest initialization failed.\n&quot;);
         EVP_MD_CTX_free(mdctx);
         exit(1);
     }
     if (!EVP_DigestUpdate(mdctx, mess1, strlen(mess1))) {
         printf(&quot;Message digest update failed.\n&quot;);
         EVP_MD_CTX_free(mdctx);
         exit(1);
     }
     if (!EVP_DigestUpdate(mdctx, mess2, strlen(mess2))) {
         printf(&quot;Message digest update failed.\n&quot;);
         EVP_MD_CTX_free(mdctx);
         exit(1);
     }
     if (!EVP_DigestFinal_ex(mdctx, md_value, &amp;md_len)) {
         printf(&quot;Message digest finalization failed.\n&quot;);
         EVP_MD_CTX_free(mdctx);
         exit(1);
     }
     EVP_MD_CTX_free(mdctx);
     printf(&quot;Digest is: &quot;);
     for (i = 0; i &lt; md_len; i++)
         printf(&quot;%02x&quot;, md_value[i]);
     printf(&quot;\n&quot;);
     exit(0);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>openssl-dgst</b>(1), <b>evp</b>(7), <b>OSSL_PROVIDER</b>(3), <b>OSSL_PARAM</b>(3), <b>property</b>(7), &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7), <b>provider-digest</b>(7), <b>life_cycle-digest</b>(7)</p>
<p>The full list of digest algorithms are provided below.</p>
<p><b>EVP_blake2b512</b>(3), <b><a href="/docs/linux/man/3-evp_md2/">EVP_md2</a></b>(3), <b><a href="/docs/linux/man/3-evp_md4/">EVP_md4</a></b>(3), <b><a href="/docs/linux/man/3-evp_md5/">EVP_md5</a></b>(3), <b>EVP_mdc2</b>(3), <b>EVP_ripemd160</b>(3), <b><a href="/docs/linux/man/3-evp_sha1/">EVP_sha1</a></b>(3), <b>EVP_sha224</b>(3), <b>EVP_sha3_224</b>(3), <b>EVP_sm3</b>(3), <b>EVP_whirlpool</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_MD_CTX_create()</b> and <b>EVP_MD_CTX_destroy()</b> functions were renamed to <b>EVP_MD_CTX_new()</b> and <b>EVP_MD_CTX_free()</b> in OpenSSL 1.1.0, respectively.</p>
<p>The link between digests and signing algorithms was fixed in OpenSSL 1.0 and later, so now <b>EVP_sha1()</b> can be used with RSA and DSA.</p>
<p>The <b>EVP_dss1()</b> function was removed in OpenSSL 1.1.0.</p>
<p>The <b>EVP_MD_CTX_set_pkey_ctx()</b> function was added in OpenSSL 1.1.1.</p>
<p>The <b>EVP_Q_digest()</b>, <b>EVP_DigestInit_ex2()</b>, <b>EVP_MD_fetch()</b>, <b>EVP_MD_free()</b>, <b>EVP_MD_up_ref()</b>, <b>EVP_MD_get_params()</b>, <b>EVP_MD_CTX_set_params()</b>, <b>EVP_MD_CTX_get_params()</b>, <b>EVP_MD_gettable_params()</b>, <b>EVP_MD_gettable_ctx_params()</b>, <b>EVP_MD_settable_ctx_params()</b>, <b>EVP_MD_CTX_settable_params()</b> and <b>EVP_MD_CTX_gettable_params()</b> functions were added in OpenSSL 3.0.</p>
<p>The <b>EVP_MD_type()</b>, <b>EVP_MD_nid()</b>, <b>EVP_MD_name()</b>, <b>EVP_MD_pkey_type()</b>, <b>EVP_MD_size()</b>, <b>EVP_MD_block_size()</b>, <b>EVP_MD_flags()</b>, <b>EVP_MD_CTX_size()</b>, <b>EVP_MD_CTX_block_size()</b>, <b>EVP_MD_CTX_type()</b>, and <b>EVP_MD_CTX_md_data()</b> functions were renamed to include &quot;get&quot; or &quot;get0&quot; in their names in OpenSSL 3.0, respectively. The old names are kept as non-deprecated alias macros.</p>
<p>The <b>EVP_MD_CTX_md()</b> function was deprecated in OpenSSL 3.0; use <b>EVP_MD_CTX_get0_md()</b> instead. <b>EVP_MD_CTX_update_fn()</b> and <b>EVP_MD_CTX_set_update_fn()</b> were deprecated in OpenSSL 3.0.</p>
<p>The <b>EVP_MD_CTX_dup()</b> function was added in OpenSSL 3.1.</p>
<p>The <b>EVP_DigestSqueeze()</b> function was added in OpenSSL 3.3.</p>
<p>The <b>EVP_MD_CTX_get_size_ex()</b> and <b>EVP_xof()</b> functions were added in OpenSSL 3.4. The macros <b>EVP_MD_CTX_get_size()</b> and EVP_MD_CTX_size were changed in OpenSSL 3.4 to be aliases for <b>EVP_MD_CTX_get_size_ex()</b>, previously they were aliases for EVP_MD_get_size which returned a constant value. This is required for XOF digests since they do not have a fixed size.</p>
<p>The <b>EVP_MD_CTX_serialize()</b> and <b>EVP_MD_CTX_deserialize()</b> functions were added in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
