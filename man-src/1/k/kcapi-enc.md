---
title: "kcapi-enc(1)"
name: "kcapi-enc"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcapi-enc/"
description: "kcapi-enc – Kernel Crypto API Symmetric Cipher Crypto Helper"
---

<p>kcapi-enc – Kernel Crypto API Symmetric Cipher Crypto Helper</p> <h2>SYNOPSIS</h2>
<pre><code>kcapi-enc [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kcapi-enc</i> application provides tool to use the symmetric ciphers of the Linux kernel crypto API from the command line.</p>
<p>The input data can be provided either via STDIN or via a file that is referenced with a command line option. Similarly, the output data can either be sent to a file referenced with a command line option or to STDOUT.</p>
<p>The majority of symmetric ciphers are block ciphers requiring the input data to be multiples of the block size. <i>kcapi-enc</i> automatically adds padding when using block ciphers and input data whose size is not a multiple of the cipher's block size during encryption. An automated unpadding during decryption is only applied when the input and output data is provided as files. If either the input data is provided via STDIN or the output data is obtained via STDOUT, the unpadding is not applied.</p>
<p>The used padding schema is consistent with OpenSSL's <i>enc</i> application. Data encrypted with OpenSSL's <i>enc</i> tool can be decrypted with <i>kcapi-enc</i> and vice versa.</p>
<p>The symmetric key used for the cryptographic operation can either be provided via a file descriptor or via a password. When using a file descriptor, the provided data is taken directly as the symmetric key. As the Linux kernel crypto API does not allow specifying the used key size with the cipher algorithm name (e.g. AES-128 or AES-256 cannot be specified, but only AES), the size of the provided key defines which cipher operation is used. When providing a password, the <i>kcapi-enc</i> application derives a 256 bit key from the password using PBKDF2. PBKDF2 with HMAC-SHA256 as default transforms the password into a key. The PBKDF2 operation requires two additional input values: a salt and an iteration count. Both can be provided via the command line. If the iteration count is not specified, <i>kcapi-enc</i> determines the iteration count internally by counting how many iterations are necessary to surpass 100ms operation time. The determined number is provided via STDERR and must be re-used when decrypting the data. If the salt is not provided via command line, <i>kcapi-enc</i> generates a 256 bit salt and sends its hexadecimal representation to STDERR. This salt must be used during decryption to ensure the PBKDF2 operation generates the correct symmetric key.</p>
<p>The following options are supported when invoking <i>kcapi-enc</i>:</p>
<dl> 
<dt><b>-c</b>, <b>--cipher </b><i>NAME</i></dt> 
<dd>The <i>NAME</i> argument specifies the symmetric cipher to be used. The allowed ciphers are defined by the Linux kernel. Currently registered ciphers can be reviewed at <i>/proc/crypto</i>. The content of this file, however, can change when new ciphers are registered. The <i>NAME</i> argument is given directly to the Linux kernel crypto API. The chosen cipher must be either of type <i>skcipher</i> or of type <i>aead</i> as marked in <i>/proc/crypto</i>.</dd> 
<dt><b>-e</b>, <b>--encrypt</b></dt> 
<dd>Perform an encryption operation on the input data. This is the default behavior which implies that this option can be skipped. The input data is automatically padded if the the data size is not a multiple of the block size of the chosen cipher.</dd> 
<dt><b>-d</b>, <b>--decrypt</b></dt> 
<dd>Perform a decryption operation on the input data. Automated unpadding is performed only when the input and output data is provided via files referenced with the command line options.</dd> 
<dt><b>-i</b>, <b>--infile </b><i>FILE</i></dt> 
<dd>Use the file referenced with <i>FILE</i> as the input data. If this option is not provided, <i>kcapi-enc</i> expects the input data via STDIN.</dd> 
<dt><b>-o</b>, <b>--outfile </b><i>FILE</i></dt> 
<dd>Use the file referenced with <i>FILE</i> as the destination for the output of the cryptographic operation. If this option is not provided, <i>kcapi-enc</i> will provide the output via STDOUT.</dd> 
<dt><b>--iv </b><i>IV</i></dt> 
<dd>Use the <i>IV</i> data as initialization vector for the cryptographic operation. That <i>IV</i> value is expected to be a hexadecimal notation and must match the block size of the chosen cipher. When the CTR block chaining mode is used, the <i>IV</i> value is the start value of the counter. When using the CCM cipher, the <i>IV</i> must specify the initialization vector. If the CCM nonce should be specified instead, the option <i>--ccm-nonce</i> must be used instead.</dd> 
<dt><b>--aad </b><i>AAD</i></dt> 
<dd>For AEAD ciphers like CCM, GCM or the authenc ciphers of the Linux kernel crypto API, the additional authentication data can be provided with the <i>AAD</i> parameter. The data is expected in hexadecimal format.</dd> 
<dt><b>--tag </b><i>TAG</i></dt> 
<dd>The AEAD tag value required for the decryption operation is provided with the <i>TAG</i> parameter. This parameter is expected in hexadecimal format.</dd> 
<dt><b>--taglen </b><i>LENGTH</i></dt> 
<dd>During encryption operation of AEAD ciphers, the tag is generated. It is permissible to generate differently sized tags where the parameter <i>LENGTH</i> specifies the size of the tag value to be generated in bytes.</dd> 
<dt><b>--ccm-nonce </b><i>NONCE</i></dt> 
<dd>Use the <i>NONCE</i> data as CCM nonce as defined in SP800-38C Appendix A.2. That <i>NONCE</i> value is expected to be a hexadecimal notation and must match the constraints of SP800-38C Appendix A.2.</dd> 
<dt><b>--salt </b><i>SALT</i></dt> 
<dd>When performing the PBKDF2 operation to obtain the symmetric key from the password, the <i>SALT</i> value is used as one input parameter. To ensure the same symmetric key is generated from a given password, the same salt value must be used. This implies that during decryption, the same salt used during the encryption operation must be referenced. <i>kcapi-enc</i> is unable to determine whether the symmetric key derived from the password is the correct one to decrypt the data, because any symmetric key will always successfully decrypt data. Yet, the resulting data may be different from what is expected.</dd> 
<dt><b>-p</b>, <b>--passwd </b><i>PASSWORD</i></dt> 
<dd>The <i>PASSWORD</i> parameter provides the password from which the symmetric key is derived used to encrypt or decrypt the data. <b>WARNING</b> The password provided with the command line can be seen from other applications or users when inspecting the <i>/proc</i> file system! Thus, a password SHOULD NOT be used via the command line and the <i>passwdfd</i> option should be used instead.</dd> 
<dt><b>--passwdfd </b><i>FD</i></dt> 
<dd>Instead of providing the password via command line, it can be injected into <i>kcapi-enc</i> using a file descriptor. The file descriptor number the password will be send through can be provided with the <i>FD</i> option.</dd> 
<dt><b>--pbkdfiter </b><i>NUM</i></dt> 
<dd>Perform <i>NUM</i> iterations of the PBKDF2 operation to derive the symmetric key. If this option is not supplied, <i>kcapi-enc</i> determines a number of iterations that is large enough to surpass 100ms operational time for the PBKDF2 function. The determined iteration number is logged and must be reused if the same symmetric key is to be generated from the same password.</dd> 
<dt><b>--pbkdfmac </b><i>MAC</i></dt> 
<dd>Use the keyed message digest referenced with <i>MAC</i> for the PBKDF2 operation. If this option is not supplied, the default of <i>hmac(sha256)</i> is used.</dd> 
<dt><b>--key-len </b><i>LENGTH</i></dt> 
<dd><i>LENGTH</i> specifies length of the key passed to the cipher algorithm. <i>kcapi-enc</i> uses 32-byte key by default.</dd> 
<dt><b>--keyfd </b><i>FD</i></dt> 
<dd>To provide a symmetric key that is directly used for the cryptographic operation, the file descriptor referenced with <i>FD</i> must be used. Using a file descriptor is intentionally the only way to provide a symmetric key to <i>kcapi-enc</i>.</dd> 
<dt><b>--nounpad</b></dt> 
<dd>During decryption and when the input data is provided via a file as well as the output is written to a file, <i>kcapi-enc</i> automatically tries to detect a padding and removes the padding data. If this automated unpadding is not desired, the <i>nounpad</i> option will prevent the unpadding.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable a verbose operation of <i>kcapi-enc</i>. Using this option multiple times increases the verbosity.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Prevent the generation of any log output. Note, some log output would be needed for proper operation like the display of the number of PBKDF2 iterations or the internally generated PBKDF2 salt. During quiet operation, none of this information is displayed. Note, both information can also be supplied via the command line so that <i>kcapi-enc</i> does not need to generate this information.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help text.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the version number of the <i>kcapi-enc</i> application.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kcapi-dgst</b>(1) <b>kcapi-hasher</b>(1) <b>kcapi-rng</b>(1)</p>
