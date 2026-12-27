---
title: "mlx5dv_dek_destroy(3)"
name: "mlx5dv_dek_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_dek_destroy/"
description: "mlx5dv_dek_create – Creates a DEK"
---

<p>mlx5dv_dek_create – Creates a DEK</p>
<p>mlx5dv_dek_query - Queries a DEK’s attributes</p>
<p>mlx5dv_dek_destroy - Destroys a DEK</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_dek *mlx5dv_dek_create(<b>struct</b> ibv_context *context,
                     <b>struct</b> mlx5dv_dek_init_attr *init_attr);
int mlx5dv_dek_query(<b>struct</b> mlx5dv_dek *dek, <b>struct</b> mlx5dv_dek_attr *attr);
int mlx5dv_dek_destroy(<b>struct</b> mlx5dv_dek *dek);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Data Encryption Keys (DEKs) are used to encrypt and decrypt transmitted data. After a DEK is created, it can be configured in MKeys for crypto offload operations. DEKs are not persistent and are destroyed upon process exit. Therefore, software process needs to re-create all needed DEKs on startup.</p>
<p><b>mlx5dv_dek_create()</b> creates a new DEK with the attributes specified in <i>init_attr</i>. A pointer to the newly created dek is returned, which can be used for DEK query, DEK destruction and when configuring a MKey for crypto offload operations.</p>
<p>The DEK can be either wrapped or in plaintext and the format that should be used is determined by the specified crypto_login object.</p>
<p>To create a wrapped DEK, the application must have a valid crypto login object prior to creating the DEK. Creating a wrapped DEK can be performed in two ways: 1. Call <b>mlx5dv_crypto_login_create()</b> to obtain a crypto login object. Indicate that the DEK is wrapped by setting <b>MLX5DV_DEK_INIT_ATTR_CRYPTO_LOGIN</b> value in <i>comp_mask</i> and passing the crypto login object in <i>crypto_login</i> field of <i>init_attr</i>. Fill the other DEK attributes and create the DEK.</p>
<dl> 
<dt>2.</dt> 
<dd>Call <b>mlx5dv_crypto_login()</b> i.e., the old API. Supply credential, import_kek_id</dd>
</dl>
<p>To create a plaintext DEK, the application must indicate that the DEK is in plaintext by setting <b>MLX5DV_DEK_INIT_ATTR_CRYPTO_LOGIN</b> value in <i>comp_mask</i> and passing NULL value in <i>crypto_login</i> field of <i>init_attr</i>, fill the other DEK attributes and create the DEK.</p>
<p>To use the created DEK (either wrapped or plaintext) in a MKey, a valid crypto login object or session is not needed. Revoking the import KEK or credential that were used for the crypto login object or session (and therefore rendering the crypto login invalid) does not prevent using a created DEK.</p>
<p><b>mlx5dv_dek_query()</b> queries the DEK specified by <i>dek</i> and returns the queried attributes in <i>attr</i>. A valid crypto login object or session is not required to query a plaintext DEK. On the other hand, to query a wrapped DEK a valid crypto login object or session must be present.</p>
<p><b>mlx5dv_dek_destroy()</b> destroys the DEK specified by <i>dek</i>.</p> <h2>ARGUMENTS</h2> <h3>context</h3>
<p>The device context to create the DEK with.</p> <h3>init_attr</h3>
<dl> 
 
<dd> <pre><b>enum</b> mlx5dv_dek_init_attr_mask {
    MLX5DV_DEK_INIT_ATTR_CRYPTO_LOGIN = 1 &lt;&lt; 0,
};
<b>struct</b> mlx5dv_dek_init_attr {
    <b>enum</b> mlx5dv_crypto_key_size key_size;
    bool has_keytag;
    <b>enum</b> mlx5dv_crypto_key_purpose key_purpose;
    <b>struct</b> ibv_pd *pd;
    char opaque[8];
    char key[128];
    uint64_t comp_mask; <i>/* Use enum mlx5dv_dek_init_attr_mask */</i>
    <b>struct</b> mlx5dv_crypto_login_obj *crypto_login;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>key_size</i></dt> 
<dd>The size of the key, can be one of the following</dd>
</dl> <dl> 
<dt><b>MLX5DV_CRYPTO_KEY_SIZE_128</b></dt> 
<dd>Key size is 128 bit.</dd> 
<dt><b>MLX5DV_CRYPTO_KEY_SIZE_256</b></dt> 
<dd>Key size is 256 bit.</dd>
</dl> <dl> 
<dt><i>has_keytag</i></dt> 
<dd>Whether the DEK has a keytag or not. If set, the key should include a 8 Bytes keytag. Keytag is used to verify that the DEK being used by a MKey is the expected DEK. This is done by comparing the keytag that was defined during DEK creation with the keytag provided in the MKey crypto configuration, and failing the operation if they are different.</dd> 
<dt><i>key_purpose</i></dt> 
<dd>The purpose of the key, currently can only be the following value</dd>
</dl> <dl> 
<dt><b>MLX5DV_CRYPTO_KEY_PURPOSE_AES_XTS</b></dt> 
<dd>The key will be used for AES-XTS crypto engine.</dd>
</dl> <dl> 
<dt><i>pd</i></dt> 
<dd>The protection domain to be associated with the DEK.</dd> 
<dt><i>opaque</i></dt> 
<dd>Plaintext metadata to describe the key.</dd> 
<dt><i>key</i></dt> 
<dd>The key that will be used for encryption and decryption of transmitted data. For plaintext DEK <i>key</i> must be provided in plaintext. For wrapped DEK <i>key</i> must be provided wrapped by the import KEK that was specified in the crypto login. Actual size and layout of this field depend on the provided <i>key_size</i> and <i>has_keytag</i> fields, as well as on the format of the key (plaintext or wrapped). <i>key</i> should be constructed according to the following table.</dd>
</dl> <p>DEK <i>key</i> Field Construction.</p>
<table> <tr style="border-bottom-style: solid;"> <td>Import Method</td> <td>Has Keytag</td> <td>Key size</td> <td>Key Layout</td> </tr> <tr> <td>Plaintext</td> <td>No</td> <td>128 Bit</td> <td>key1_128b + key2_128b</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>Plaintext</td> <td>No</td> <td>256 Bit</td> <td>key1_256b + key2_256b</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>Plaintext</td> <td>Yes</td> <td>128 Bit</td> <td>key1_128b + key2_128b + keytag_64b</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>Plaintext</td> <td>Yes</td> <td>256 Bit</td> <td>key1_256b + key2_256b + keytag_64b</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>Wrapped</td> <td>No</td> <td>128 Bit</td> <td>ENC(iv_64b + key1_128b + key2_128b)</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>Wrapped</td> <td>No</td> <td>256 Bit</td> <td>ENC(iv_64b + key1_256b + key2_256b)</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>Wrapped</td> <td>Yes</td> <td>128 Bit</td> <td>ENC(iv_64b + key1_128b + key2_128b + keytag_64b)</td> </tr> <tr> <td></td> <td></td> <td></td> <td></td> </tr> <tr> <td>Wrapped</td> <td>Yes</td> <td>256 Bit</td> <td>ENC(iv_64b + key1_256b + key2_256b + keytag_64b)</td> </tr>
</table>
<p>Where ENC() is AES key wrap algorithm and iv_64b is 0xA6A6A6A6A6A6A6A6 as per the NIST SP 800-38F AES key wrap spec.</p>
<p>The following example shows how to wrap a 128 bit key that has keytag using a 128 bit import KEK in OpenSSL:</p>
<dl> 
 
<dd> <pre>#include <b>&lt;openssl/evp.h&gt;</b>
unsigned char import_kek[16]; <i>/* 128 bit import KEK in plaintext for wrapping */</i>
unsigned char iv[8] = {0xA6, 0xA6, 0xA6, 0xA6, 0xA6, 0xA6, 0xA6, 0xA6};
<i>/*</i>
<i> * Indexes 0-15 are key1 in plaintext, indexes 16-31 are key2 in plaintext,</i>
<i> * and indexes 32-39 are key_tag in plaintext.</i>
<i> */</i>
unsigned char key[40];
unsigned char wrapped_key[48];
EVP_CIPHER_CTX *ctx;
int len;
ctx = EVP_CIPHER_CTX_new();
EVP_CIPHER_CTX_set_flags(ctx, EVP_CIPHER_CTX_FLAG_WRAP_ALLOW);
EVP_EncryptInit_ex(ctx, EVP_aes_128_wrap(), NULL, import_kek, iv);
EVP_EncryptUpdate(ctx, wrapped_key, &amp;len, key, <b>sizeof</b>(key));
EVP_EncryptFinal_ex(ctx, wrapped_key + len, &amp;len);
EVP_CIPHER_CTX_free(ctx);
    </pre> </dd>
</dl> <dl> 
<dt><i>comp_mask</i></dt> 
<dd>Currently can be the following value:</dd>
</dl> <p><b>MLX5DV_DEK_INIT_ATTR_CRYPTO_LOGIN</b>, which indicates that <i>crypto_login</i> field is applicable.</p> <dl> 
<dt><i>crypto_login</i></dt> 
<dd>Pointer to a crypto login object. If set to a valid crypto login object, indicates that this is a wrapped DEK that will be created using the given crypto login object. If set to NULL, indicates that this is a plaintext DEK. Must be NULL if <b>MLX5DV_DEK_INIT_ATTR_CRYPTO_LOGIN</b> is not set. Only relevant when comp_mask is set with <i>MLX5DV_DEK_INIT_ATTR_CRYPTO_LOGIN</i></dd>
</dl> <h3>dek</h3>
<dl> 
 
<dd> <pre>Pointer to an existing DEK to query or to destroy.
    </pre> </dd>
</dl> <h3>attr</h3>
<dl> 
 
<dd> <pre>DEK attributes to be populated when querying a DEK.
    </pre> </dd> 
 
<dd> <pre><b>struct</b> mlx5dv_dek_attr {
    <b>enum</b> mlx5dv_dek_state state;
    char opaque[8];
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>state</i></dt> 
<dd>The state of the DEK, can be one of the following</dd>
</dl> <dl> 
<dt><b>MLX5DV_DEK_STATE_READY</b></dt> 
<dd>The key is ready for use. This is the state of the key when it is first created.</dd> 
<dt><b>MLX5DV_DEK_STATE_ERROR</b></dt> 
<dd>The key is unusable. The key needs to be destroyed and re-created in order to be used. This can happen, for example, due to DEK memory corruption.</dd>
</dl> <dl> 
<dt><i>opaque</i></dt> 
<dd>Plaintext metadata to describe the key.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_dek_create()</b> returns a pointer to a new <i>struct</i> <i>mlx5dv_dek</i> on success. On error NULL is returned and errno is set.</p>
<p><b>mlx5dv_dek_query()</b> returns 0 on success and updates <i>attr</i> with the queried DEK attributes. On error errno value is returned.</p>
<p><b>mlx5dv_dek_destroy()</b> returns 0 on success and errno value on error.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_crypto_login</b>(3), <b>mlx5dv_crypto_login_create</b>(3), <b><a href="/docs/linux/man/3-mlx5dv_query_device/">mlx5dv_query_device</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Avihai Horon <a href="mailto:avihaih@nvidia.com">avihaih@nvidia.com</a></p>
