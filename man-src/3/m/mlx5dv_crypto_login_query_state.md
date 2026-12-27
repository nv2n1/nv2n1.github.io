---
title: "mlx5dv_crypto_login_query_state(3)"
name: "mlx5dv_crypto_login_query_state"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_crypto_login_query_state/"
description: "mlx5dv_crypto_login – Creates a crypto login session"
---

<p>mlx5dv_crypto_login – Creates a crypto login session</p>
<p>mlx5dv_crypto_login_query_state - Queries the state of the current crypto login session</p>
<p>mlx5dv_crypto_logout - Logs out from the current crypto login session</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_crypto_login(<b>struct</b> ibv_context *context,
            <b>struct</b> mlx5dv_crypto_login_attr *login_attr);
int mlx5dv_crypto_login_query_state(<b>struct</b> ibv_context *context,
                    <b>enum</b> mlx5dv_crypto_login_state *state);
int mlx5dv_crypto_logout(<b>struct</b> ibv_context *context);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>When using a crypto engine that is in wrapped import method, an active crypto login session must be present in order to create and query Data Encryption Keys (DEKs).</p>
<p><b>mlx5dv_crypto_login()</b> Creates a crypto login session with the credential given in <i>login_attr</i> and associates it with <i>context</i>. Only one active crypto login session can be associated per device context.</p>
<p><b>mlx5dv_crypto_login_query_state()</b> queries the state of the crypto login session associated with <i>context</i> and returns the state in <i>state</i>, which indicates whether it is valid, invalid or doesn’t exist. A valid crypto login session can become invalid if the credential or the import KEK used in the crypto login session were deleted during the login session (for example by a crypto officer). In this case, <b>mlx5dv_crypto_logout()</b> should be called to destroy the current invalid crypto login session and if still necessary, <b>mlx5dv_crypto_login()</b> should be called to create a new crypto login session with valid credential and import KEK.</p>
<p><b>mlx5dv_crypto_logout()</b> logs out from the current crypto login session associated with <i>context</i>.</p>
<p>Existing DEKs that were previously loaded to the device during a crypto login session don’t need an active crypto login session in order to be used (in MKey or during traffic).</p> <h2>ARGUMENTS</h2> <h3>context</h3>
<p>The device context to associate the crypto login session with.</p> <h3>login_attr</h3>
<p>Crypto login attributes specify the credential to login with and the import KEK to be used for secured communications during the crypto login session.</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_crypto_login_attr {
    uint32_t credential_id;
    uint32_t import_kek_id;
    char credential[48];
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>credential_id</i></dt> 
<dd>An ID of a credential, from the credentials stored on the device, that indicates the credential that should be validated against the credential provided in <i>credential</i>.</dd> 
<dt><i>import_kek_id</i></dt> 
<dd>An ID of an import KEK, from the import KEKs stored on the device, that indicates the import KEK that will be used for unwrapping the credential provided in <i>credential</i> and also for all other secured communications during the crypto login session.</dd> 
<dt><i>credential</i></dt> 
<dd>The credential to login with. Must be provided wrapped by the AES key wrap algorithm using the import KEK indicated by <i>import_kek_id</i>.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved For future extension, must be 0 now.</dd>
</dl> <h3>state</h3>
<p>Indicates the state of the current crypto login session. can be one of MLX5DV_CRYPTO_LOGIN_STATE_VALID, MLX5DV_CRYPTO_LOGIN_STATE_NO_LOGIN and MLX5DV_CRYPTO_LOGIN_STATE_INVALID.</p> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_crypto_login()</b> returns 0 on success and errno value on error.</p>
<p><b>mlx5dv_crypto_login_query_state()</b> returns 0 on success and updates <i>state</i> with the queried state. On error, errno value is returned.</p>
<p><b>mlx5dv_crypto_logout()</b> returns 0 on success and errno value on error.</p> <h2>ERRORS</h2>
<dl> 
<dt>EEXIST</dt> 
<dd>A crypto login session already exists.</dd> 
<dt>EINVAL</dt> 
<dd>Invalid attributes were provided, or one or more of <i>credential</i>, <i>credential_id</i> and <i>import_kek_id</i> are invalid.</dd> 
<dt>ENOENT</dt> 
<dd>No crypto login session exists.</dd>
</dl> <h2>AUTHORS</h2>
<p>Avihai Horon <a href="mailto:avihaih@nvidia.com">avihaih@nvidia.com</a></p>
