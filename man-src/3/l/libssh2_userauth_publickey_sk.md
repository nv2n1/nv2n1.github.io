---
title: "libssh2_userauth_publickey_sk(3)"
name: "libssh2_userauth_publickey_sk"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_userauth_publickey_sk/"
description: "libssh2_userauth_publickey_sk – authenticate a session with a FIDO2 authenticator"
---

<p>libssh2_userauth_publickey_sk – authenticate a session with a FIDO2 authenticator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_userauth_publickey_sk(LIBSSH2_SESSION *session,
                              const char *username,
                              size_t username_len,
                              const unsigned char *publickeydata,
                              size_t publickeydata_len,
                              const char *privatekeydata,
                              size_t privatekeydata_len,
                              const char *passphrase,
                              LIBSSH2_USERAUTH_SK_SIGN_FUNC((*sign_callback)),
                              void **abstract);</code></pre><h2>CALLBACK</h2>
<pre>#define LIBSSH2_SK_PRESENCE_REQUIRED     0x01
#define LIBSSH2_SK_VERIFICATION_REQUIRED 0x04
typedef struct _LIBSSH2_SK_SIG_INFO {
    uint8_t flags;
    uint32_t counter;
    unsigned char *sig_r;
    size_t sig_r_len;
    unsigned char *sig_s;
    size_t sig_s_len;
} LIBSSH2_SK_SIG_INFO;
int name(LIBSSH2_SESSION *session, LIBSSH2_SK_SIG_INFO *sig_info,
         const unsigned char *data, size_t data_len, int algorithm,
         uint8_t flags, const char *application,
         const unsigned char *key_handle, size_t handle_len,
         void **abstract);</pre> <h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>username</i> - Name of user to attempt authentication for.</p>
<p><i>username_len</i> - Length of username parameter.</p>
<p><i>publickeydata</i> - Buffer containing the contents of a public key file. If NULL, the public key will be extracted from the privatekeydata. When using certificate authentication, this buffer should contain the public certificate data.</p>
<p><i>publickeydata_len</i> - Length of public key data.</p>
<p><i>privatekeydata</i> - Buffer containing the contents of a private key file.</p>
<p><i>privatekeydata_len</i> - Length of private key data.</p>
<p><i>passphrase</i> - Passphrase to use when decoding private key file.</p>
<p><i>sign_callback</i> - Callback to communicate with FIDO2 authenticator.</p>
<p><i>abstract</i> - User-provided data to pass to callback.</p>
<p>Attempt FIDO2 authentication. using either the sk-ssh-ed25519@openssh.com or sk-ecdsa-sha2-nistp256@openssh.com key exchange algorithms.</p>
<p>This function is only supported when libssh2 is backed by OpenSSL.</p>
 <h2>CALLBACK DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>sig_info</i> - Filled in by the callback with the signature and accompanying information from the authenticator.</p>
<p><i>data</i> - The data to sign.</p>
<p><i>data_len</i> - The length of the data parameter.</p>
<p><i>algorithm</i> - The signing algorithm to use. Possible values are LIBSSH2_HOSTKEY_TYPE_ED25519 and LIBSSH2_HOSTKEY_TYPE_ECDSA_256.</p>
<p><i>flags</i> - A bitmask specifying options for the authenticator. When LIBSSH2_SK_PRESENCE_REQUIRED is set, the authenticator requires a touch. When LIBSSH2_SK_VERIFICATION_REQUIRED is set, the authenticator requires a PIN. Many servers and authenticators do not work properly when LIBSSH2_SK_PRESENCE_REQUIRED is not set.</p>
<p><i>application</i> - A user-defined string to use as the RP name for the authenticator. Usually &quot;ssh:&quot;.</p>
<p><i>key_handle</i> - The key handle to use for the authenticator's allow list.</p>
<p><i>handle_len</i> - The length of the key_handle parameter.</p>
<p><i>abstract</i> - User-defined data. When a PIN is required, use this to pass in the PIN, or a function pointer to retrieve the PIN.</p>
<p>The <i>sign_callback</i> is responsible for communicating with the hardware authenticator to generate a signature. On success, the signature information must be placed in the `<i>sig_info</i> sig_info parameter and the callback must return 0. On failure, it should return a negative number.</p>
<p>The fields of the LIBSSH2_SK_SIG_INFO are as follows.</p>
<p><i>flags</i> - A bitmask specifying options for the authenticator. This should be read from the authenticator and not merely copied from the flags parameter to the callback.</p>
<p><i>counter</i> - A value returned from the authenticator.</p>
<p><i>sig_r</i> - For Ed25519 signatures, this contains the entire signature, as returned directly from the authenticator. For ECDSA signatures, this contains the r component of the signature in a big-endian binary representation. For both algorithms, use LIBSSH2_ALLOC to allocate memory. It will be freed by the caller.</p>
<p><i>sig_r_len</i> - The length of the sig_r parameter.</p>
<p><i>sig_s</i> - For ECDSA signatures, this contains the s component of the signature in a big-endian binary representation. Use LIBSSH2_ALLOC to allocate memory. It will be freed by the caller. For Ed25519 signatures, set this to NULL.</p>
<p><i>sig_s_len</i> - The length of the sig_s parameter.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p>Some of the errors this function may return include:</p>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_AUTHENTICATION_FAILED</i> - failed, invalid username/key.</p> <h2>AVAILABILITY</h2>
<p>Added in libssh2 1.10.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
