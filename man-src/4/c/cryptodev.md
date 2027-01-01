---
title: "cryptodev(4)"
name: "cryptodev"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cryptodev/"
description: "crypto, cryptodev – user-mode access to hardware-accelerated cryptography"
---

<p><code>crypto</code>, <code>cryptodev</code> – user-mode access to hardware-accelerated cryptography</p> <h2>SYNOPSIS</h2>
<p>device crypto device cryptodev</p><pre><code>#include &lt;sys/ioctl.h&gt;
#include &lt;sys/time.h&gt;
#include &lt;crypto/cryptodev.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>crypto</code> driver gives user-mode applications access to hardware-accelerated cryptographic transforms as implemented by the crypto(9) in-kernel interface.</p>
<p>The /dev/crypto special device provides an <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) based interface. User-mode applications open the special device and then issue <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls on the descriptor. User-mode access to /dev/crypto is controlled by two <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables: <code>kern.userasymcrypto</code> and <code>kern.cryptodevallowsoft</code>.</p>
<p>The <code>crypto</code> device provides two distinct modes of operation: one mode for symmetric-keyed cryptographic requests and digests, and a second mode for both asymmetric-key (public-key/private-key) requests and modular arithmetic (for Diffie-Hellman key exchange and other cryptographic protocols). The two modes are described separately below.</p> <h2>THEORY OF OPERATION</h2>
<p>Regardless of whether symmetric-key or asymmetric-key operations are to be performed, use of the device requires a basic series of steps:</p>
<ol> <li>Open the /dev/crypto device.</li> <li>Create a new cryptography file descriptor via <code>CRIOGET</code> to use for all subsequent <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands.</li> <li>Close the /dev/crypto device.</li> <li>If any symmetric-keyed cryptographic or digest operations will be performed, create a session with <code>CIOCGSESSION</code>. Most applications will require at least one symmetric session. Since cipher and MAC keys are tied to sessions, many applications will require more. Asymmetric operations do not use sessions.</li> <li>Submit requests, synchronously with <code>CIOCCRYPT</code> (symmetric), <code>CIOCCRYPTAEAD</code> (symmetric), or <code>CIOCKEY</code> (asymmetric).</li> <li>Optionally destroy a session with <code>CIOCFSESSION</code>.</li> <li>Close the cryptography file descriptor with <a href="/docs/linux/man/2-close/">close</a>(2). This will automatically close any remaining sessions associated with the file desriptor.</li>
</ol> <h2>SYMMETRIC-KEY OPERATION</h2>
<p>The symmetric-key operation mode provides a context-based API to traditional symmetric-key encryption (or privacy) algorithms, or to keyed and unkeyed one-way hash (HMAC and MAC) algorithms. The symmetric-key mode also permits fused operation, where the hardware performs both a privacy algorithm and an integrity-check algorithm in a single pass over the data: either a fused encrypt/HMAC-generate operation, or a fused HMAC-verify/decrypt operation.</p>
<p>To use symmetric mode, you must first create a session specifying the algorithm(s) and key(s) to use; then issue encrypt or decrypt requests against the session.</p> <h3>Algorithms</h3>
<p>For a list of supported algorithms, see crypto(7) and crypto(9).</p> <h3>IOCTL Request Descriptions</h3>
<dl> 
<dt><code>CRIOGET</code> <var>int *fd</var></dt> 
<dd>Clone the fd argument to <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), yielding a new file descriptor for the creation of sessions.</dd> 
<dt><code>CIOCFINDDEV</code> <var>struct crypt_find_op *fop</var></dt> 
<dd> <pre>struct crypt_find_op {
    int     crid;       /* driver id + flags */
    char    name[32];   /* device/driver name */
};

    </pre> If <var>crid</var> is -1, then find the driver named <var>name</var> and return the id in <var>crid</var>. If <var>crid</var> is not -1, return the name of the driver with <var>crid</var> in <var>name</var>. In either case, if the driver is not found, <code>ENOENT</code> is returned.</dd> 
<dt><code>CIOCGSESSION</code> <var>struct session_op *sessp</var></dt> 
<dd> <pre>struct session_op {
    u_int32_t cipher;	/* e.g. CRYPTO_DES_CBC */
    u_int32_t mac;	/* e.g. CRYPTO_MD5_HMAC */

    u_int32_t keylen;	/* cipher key */
    const void *key;
    int mackeylen;	/* mac key */
    const void *mackey;

    u_int32_t ses;	/* returns: ses # */
};

    </pre> Create a new cryptographic session on a file descriptor for the device; that is, a persistent object specific to the chosen privacy algorithm, integrity algorithm, and keys specified in <var>sessp</var>. The special value 0 for either privacy or integrity is reserved to indicate that the indicated operation (privacy or integrity) is not desired for this session. <p>Multiple sessions may be bound to a single file descriptor. The session ID returned in <var>sessp-&gt;ses</var> is supplied as a required field in the symmetric-operation structure <var>crypt_op</var> for future encryption or hashing requests.</p> <p>For non-zero symmetric-key privacy algorithms, the privacy algorithm must be specified in <var>sessp-&gt;cipher</var>, the key length in <var>sessp-&gt;keylen</var>, and the key value in the octets addressed by <var>sessp-&gt;key</var>.</p> <p>For keyed one-way hash algorithms, the one-way hash must be specified in <var>sessp-&gt;mac</var>, the key length in <var>sessp-&gt;mackey</var>, and the key value in the octets addressed by <var>sessp-&gt;mackeylen</var>.</p> <p>Support for a specific combination of fused privacy and integrity-check algorithms depends on whether the underlying hardware supports that combination. Not all combinations are supported by all hardware, even if the hardware supports each operation as a stand-alone non-fused operation.</p> </dd> 
<dt><code>CIOCGSESSION2</code> <var>struct session2_op *sessp</var></dt> 
<dd> <pre>struct session2_op {
    u_int32_t cipher;	/* e.g. CRYPTO_DES_CBC */
    u_int32_t mac;	/* e.g. CRYPTO_MD5_HMAC */

    u_int32_t keylen;	/* cipher key */
    const void *key;
    int mackeylen;	/* mac key */
    const void *mackey;

    u_int32_t ses;	/* returns: ses # */
    int	crid;		/* driver id + flags (rw) */
    int	pad[4];		/* for future expansion */
};

    </pre> This request is similar to CIOGSESSION except that <var>sessp-&gt;crid</var> requests either a specific crypto device or a class of devices (software vs hardware). The <var>sessp-&gt;pad</var> field must be initialized to zero.</dd> 
<dt><code>CIOCCRYPT</code> <var>struct crypt_op *cr_op</var></dt> 
<dd> <pre>struct crypt_op {
    u_int32_t ses;
    u_int16_t op;	/* e.g. COP_ENCRYPT */
    u_int16_t flags;
    u_int len;
    caddr_t src, dst;
    caddr_t mac;		/* must be large enough for result */
    caddr_t iv;
};

    </pre> Request a symmetric-key (or hash) operation. To encrypt, set <var>cr_op-&gt;op</var> to <code>COP_ENCRYPT</code>. To decrypt, set <var>cr_op-&gt;op</var> to <code>COP_DECRYPT</code>. The field <var>cr_op-&gt;len</var> supplies the length of the input buffer; the fields <var>cr_op-&gt;src</var>, <var>cr_op-&gt;dst</var>, <var>cr_op-&gt;mac</var>, <var>cr_op-&gt;iv</var> supply the addresses of the input buffer, output buffer, one-way hash, and initialization vector, respectively. If a session is using both a privacy algorithm and a hash algorithm, the request will generate a hash of the input buffer before generating the output buffer by default. If the <code>COP_F_CIPHER_FIRST</code> flag is included in the <var>cr_op-&gt;flags</var> field, then the request will generate a hash of the output buffer after executing the privacy algorithm.</dd> 
<dt><code>CIOCCRYPTAEAD</code> <var>struct crypt_aead *cr_aead</var></dt> 
<dd> <pre>struct crypt_aead {
    u_int32_t ses;
    u_int16_t op;	/* e.g. COP_ENCRYPT */
    u_int16_t flags;
    u_int len;
    u_int aadlen;
    u_int ivlen;
    caddr_t src, dst;
    caddr_t aad;
    caddr_t tag;		/* must be large enough for result */
    caddr_t iv;
};

    </pre> The <code>CIOCCRYPTAEAD</code> is similar to the <code>CIOCCRYPT</code> but provides additional data in <var>cr_aead-&gt;aad</var> to include in the authentication mode.</dd> 
<dt><code>CIOCFSESSION</code> <var>u_int32_t ses_id</var></dt> 
<dd>Destroys the session identified by <var>ses_id</var>.</dd>
</dl> <h2>ASYMMETRIC-KEY OPERATION</h2> <h3>Asymmetric-key algorithms</h3>
<p>Contingent upon hardware support, the following asymmetric (public-key/private-key; or key-exchange subroutine) operations may also be available:</p>

<table> <tr> <td><i>Algorithm</i></td> <td>Input parameter</td> <td>Output parameter</td> </tr> <tr> <td><i> </i></td> <td>Count</td> <td>Count</td> </tr> <tr> <td><code>CRK_MOD_EXP</code></td> <td>3</td> <td>1</td> </tr> <tr> <td><code>CRK_MOD_EXP_CRT</code></td> <td>6</td> <td>1</td> </tr> <tr> <td><code>CRK_DSA_SIGN</code></td> <td>5</td> <td>2</td> </tr> <tr> <td><code>CRK_DSA_VERIFY</code></td> <td>7</td> <td>0</td> </tr> <tr> <td><code>CRK_DH_COMPUTE_KEY</code></td> <td>3</td> <td>1</td> </tr>
</table>
<p>See below for discussion of the input and output parameter counts.</p> <h3>Asymmetric-key commands</h3>
<dl> 
<dt><code>CIOCASYMFEAT</code> <var>int *feature_mask</var></dt> 
<dd>Returns a bitmask of supported asymmetric-key operations. Each of the above-listed asymmetric operations is present if and only if the bit position numbered by the code for that operation is set. For example, <code>CRK_MOD_EXP</code> is available if and only if the bit (1 &lt;&lt; <code>CRK_MOD_EXP</code>) is set.</dd> 
<dt><code>CIOCKEY</code> <var>struct crypt_kop *kop</var></dt> 
<dd> <pre>struct crypt_kop {
    u_int crk_op;		/* e.g. CRK_MOD_EXP */
    u_int crk_status;		/* return status */
    u_short crk_iparams;	/* # of input params */
    u_short crk_oparams;	/* # of output params */
    u_int crk_pad1;
    struct crparam crk_param[CRK_MAXPARAM];
};

/* Bignum parameter, in packed bytes. */
struct crparam {
    void * crp_p;
    u_int crp_nbits;
};

    </pre> Performs an asymmetric-key operation from the list above. The specific operation is supplied in <var>kop-&gt;crk_op</var>; final status for the operation is returned in <var>kop-&gt;crk_status</var>. The number of input arguments and the number of output arguments is specified in <var>kop-&gt;crk_iparams</var> and <var>kop-&gt;crk_iparams</var>, respectively. The field <var>crk_param[]</var> must be filled in with exactly <var>kop-&gt;crk_iparams + kop-&gt;crk_oparams</var> arguments, each encoded as a <var>struct crparam</var> (address, bitlength) pair. <p>The semantics of these arguments are currently undocumented.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>aesni(4), hifn(4), ipsec(4), padlock(4), safe(4), ubsec(4), crypto(7), geli(8), crypto(9)</p> <h2>HISTORY</h2>
<p>The <code>crypto</code> driver first appeared in OpenBSD 3.0. The <code>crypto</code> driver was imported to FreeBSD 5.0.</p> <h2>BUGS</h2>
<p>Error checking and reporting is weak.</p>
<p>The values specified for symmetric-key key sizes to <code>CIOCGSESSION</code> must exactly match the values expected by opencrypto(9). The output buffer and MAC buffers supplied to <code>CIOCCRYPT</code> must follow whether privacy or integrity algorithms were specified for session: if you request a non-<code>NULL</code> algorithm, you must supply a suitably-sized buffer.</p>
<p>The scheme for passing arguments for asymmetric requests is baroque.</p>
<p><code>CRIOGET</code> should not exist. It should be possible to use the <code>CIOC</code>* commands directly on a /dev/crypto file descriptor.</p>
