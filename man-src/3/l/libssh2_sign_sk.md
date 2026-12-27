---
title: "libssh2_sign_sk(3)"
name: "libssh2_sign_sk"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sign_sk/"
description: "libssh2_sign_sk – Create a signature from a FIDO2 authenticator."
---

<p>libssh2_sign_sk – Create a signature from a FIDO2 authenticator.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_sign_sk(LIBSSH2_SESSION *session,
                unsigned char **sig,
                size_t *sig_len,
                const unsigned char *data,
                size_t data_len,
                void **abstract);
typedef struct _LIBSSH2_PRIVKEY_SK {
    int algorithm;
    uint8_t flags;
    const char *application;
    const unsigned char *key_handle;
    size_t handle_len;
    LIBSSH2_USERAUTH_SK_SIGN_FUNC((*sign_callback));
    void **orig_abstract;
} LIBSSH2_PRIVKEY_SK;</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>sig</i> - A pointer to a buffer in which to place the signature. The caller is responsible for freeing the signature with LIBSSH2_FREE.</p>
<p><i>sig_len</i> - A pointer to the length of the sig parameter.</p>
<p><i>data</i> - The data to sign.</p>
<p><i>data_len</i> - The length of the data parameter.</p>
<p><i>abstract</i> - A pointer to a pointer to a LIBSSH2_PRIVKEY_SK. See description below.</p>
<p>Create a signature from a FIDO2 authenticator, using either the sk-ssh-ed25519@openssh.com or sk-ecdsa-sha2-nistp256@openssh.com key exchange algorithms.</p>
<p>The abstract parameter is a pointer to a pointer due to the internal workings of libssh2. The LIBSSH2_PRIVKEY_SK must be completely filled out, and the caller is responsible for all memory management of its fields.</p>
<p><i>algorithm</i> - The signing algorithm to use. Possible values are LIBSSH2_HOSTKEY_TYPE_ED25519 and LIBSSH2_HOSTKEY_TYPE_ECDSA_256.</p>
<p><i>flags</i> - A bitmask specifying options for the authenticator. When LIBSSH2_SK_PRESENCE_REQUIRED is set, the authenticator requires a touch. When LIBSSH2_SK_VERIFICATION_REQUIRED is set, the authenticator requires a PIN. Many servers and authenticators do not work properly when LIBSSH2_SK_PRESENCE_REQUIRED is not set.</p>
<p><i>application</i> - A user-defined string to use as the RP name for the authenticator. Usually &quot;ssh:&quot;.</p>
<p><i>key_handle</i> - The key handle to use for the authenticator's allow list.</p>
<p><i>handle_len</i> - The length of the key_handle parameter.</p>
<p><i>abstract</i> - User-defined data. When a PIN is required, use this to pass in the PIN, or a function pointer to retrieve the PIN.</p>
<p><i>key_handle</i> The decoded key handle from the private key file.</p>
<p><i>handle_len</i> The length of the key_handle parameter.</p>
<p><i>sign_callback</i> - Responsible for communicating with the hardware authenticator to generate a signature. On success, the signature information must be placed in the `<i>sig_info</i> sig_info parameter and the callback must return 0. On failure, it should return a negative number. See <b>libssh2_userauth_publickey_sk(3)</b> <br/> for more information.</p>
<p><i>orig_abstract</i> - User-defined data. When a PIN is required, use this to pass in the PIN, or a function pointer to retrieve the PIN.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure.</p> <h2>SEE ALSO</h2>
<p><b>libssh2_userauth_publickey_sk(3)</b></p>
