---
title: "mlx5dv_crypto_login_destroy(3)"
name: "mlx5dv_crypto_login_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_crypto_login_destroy/"
description: "mlx5dv_crypto_login_create – Creates a crypto login object"
---

<p>mlx5dv_crypto_login_create – Creates a crypto login object</p>
<p>mlx5dv_crypto_login_query - Queries the given crypto login object</p>
<p>mlx5dv_crypto_login_destroy - Destroys the given crypto login object</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_crypto_login_obj *
mlx5dv_crypto_login_create(<b>struct</b> ibv_context *context,
               <b>struct</b> mlx5dv_crypto_login_attr_ex *login_attr);
int mlx5dv_crypto_login_query(<b>struct</b> mlx5dv_crypto_login_obj *crypto_login,
                  <b>struct</b> mlx5dv_crypto_login_query_attr *query_attr);
int mlx5dv_crypto_login_destroy(<b>struct</b> mlx5dv_crypto_login_obj *crypto_login);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>When using a crypto engine that is in wrapped import method, a valid crypto login object must be provided in order to create and query wrapped Data Encryption Keys (DEKs).</p>
<p>A valid crypto login object is necessary only to create and query wrapped DEKs. Existing DEKs that were previously created don’t need a valid crypto login object in order to be used (in MKey or during traffic).</p>
<p><b>mlx5dv_crypto_login_create()</b> creates and returns a crypto login object with the credential given in <i>login_attr</i>. Only one crypto login object can be created per device context. The created crypto login object must be provided to <b>mlx5dv_dek_create()</b> in order to create wrapped DEKs.</p>
<p><b>mlx5dv_crypto_login_query()</b> queries the crypto login object <i>crypto_login</i> and returns the queried attributes in <i>query_attr</i>.</p>
<p><b>mlx5dv_crypto_login_destroy()</b> destroys the given crypto login object.</p> <h2>ARGUMENTS</h2> <h3>context</h3>
<p>The device context that will be associated with the crypto login object.</p> <h3>login_attr</h3>
<p>Crypto extended login attributes specify the credential to login with and the import KEK to be used for secured communications done with the crypto login object.</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_crypto_login_attr_ex {
    uint32_t credential_id;
    uint32_t import_kek_id;
    const void *credential;
    size_t credential_len;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>credential_id</i></dt> 
<dd>An ID of a credential, from the credentials stored on the device, that indicates the credential that should be validated against the credential provided in <i>credential</i>.</dd> 
<dt><i>import_kek_id</i></dt> 
<dd>An ID of an import KEK, from the import KEKs stored on the device, that indicates the import KEK that will be used for unwrapping the credential provided in <i>credential</i> and also for all other secured communications done with the crypto login object.</dd> 
<dt><i>credential</i></dt> 
<dd>The credential to login with. Credential is a piece of data used to authenticate the user for crypto login. The credential in <i>credential</i> is validated against the credential indicated by <i>credential_id</i>, which is stored on the device. The credentials must match in order for the crypto login to succeed. <i>credential</i> must be provided wrapped by the AES key wrap algorithm using the import KEK indicated by <i>import_kek_id</i>. <i>credential</i> format is ENC(iv_64b + plaintext_credential) where ENC() is AES key wrap algorithm and iv_64b is 0xA6A6A6A6A6A6A6A6 as per the NIST SP 800-38F AES key wrap spec, and plaintext_credential is the credential value stored on the device.</dd> 
<dt><i>credential_len</i></dt> 
<dd>The length of the provided <i>credential</i> value in bytes.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd>
</dl> <h3>query_attr</h3>
<dl> 
 
<dd> <pre>Crypto login attributes to be populated when querying a crypto login
object.
    </pre> </dd> 
 
<dd> <pre><b>struct</b> mlx5dv_crypto_login_query_attr {
    <b>enum</b> mlx5dv_crypto_login_state state;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>state</i></dt> 
<dd>The state of the crypto login object, can be one of the following</dd>
</dl> <dl> 
<dt><b>MLX5DV_CRYPTO_LOGIN_STATE_VALID</b></dt> 
<dd>The crypto login object is valid and can be used.</dd> 
<dt><b>MLX5DV_CRYPTO_LOGIN_STATE_INVALID</b></dt> 
<dd>The crypto login object is invalid and cannot be used. A valid crypto login object can become invalid if the credential or the import KEK used in the crypto login object were deleted while in use (for example by a crypto officer). In this case, <b>mlx5dv_crypto_login_destroy()</b> should be called to destroy the invalid crypto login object and if still necessary, <b>mlx5dv_crypto_login_create()</b> should be called to create a new crypto login object with valid credential and import KEK.</dd>
</dl> <dl> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_crypto_login_create()</b> returns a pointer to a new valid <i>struct mlx5dv_crypto_login_obj</i> on success. On error NULL is returned and errno is set.</p>
<p><b>mlx5dv_crypto_login_query()</b> returns 0 on success and fills <i>query_attr</i> with the queried attributes. On error, errno is returned.</p>
<p><b>mlx5dv_crypto_login_destroy()</b> returns 0 on success and errno on error.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_dek_create</b>(3), <b><a href="/docs/linux/man/3-mlx5dv_query_device/">mlx5dv_query_device</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Avihai Horon <a href="mailto:avihaih@nvidia.com">avihaih@nvidia.com</a></p>
