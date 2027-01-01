---
title: "munge_ctx_strerror(3)"
name: "munge_ctx_strerror"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munge_ctx_strerror/"
description: "munge_ctx_create, munge_ctx_copy, munge_ctx_destroy, munge_ctx_strerror, munge_ctx_get, munge_ctx_set – MUNGE context functions"
---

<p>munge_ctx_create, munge_ctx_copy, munge_ctx_destroy, munge_ctx_strerror, munge_ctx_get, munge_ctx_set – MUNGE context functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;munge.h&gt;
munge_ctx_t munge_ctx_create (void);
munge_ctx_t munge_ctx_copy (munge_ctx_t ctx);
void munge_ctx_destroy (munge_ctx_t ctx);
const char * munge_ctx_strerror (munge_ctx_t ctx);
munge_err_t munge_ctx_get (munge_ctx_t ctx, munge_opt_t opt, ...);
munge_err_t munge_ctx_set (munge_ctx_t ctx, munge_opt_t opt, ...);
cc `pkg-config --cflags --libs munge` -o foo foo.c</code></pre><h2>DESCRIPTION</h2>
<p>The <b>munge_ctx_create</b>() function creates and returns a new MUNGE context, or NULL on error.</p>
<p>The <b>munge_ctx_copy</b>() function copies the context <i>ctx</i> and returns a new MUNGE context, or NULL on error.</p>
<p>The <b>munge_ctx_destroy</b>() function destroys the context <i>ctx</i>.</p>
<p>The <b>munge_ctx_strerror</b>() function returns a descriptive text string describing the MUNGE error number according to the context <i>ctx</i>, or NULL if no error condition exists. This may provide a more detailed error message than that returned by <b>munge_strerror</b>().</p>
<p>The <b>munge_ctx_get</b>() function gets the value for the option <i>opt</i> associated with the MUNGE context <i>ctx</i>, storing the result in the subsequent pointer argument. If the result is a string, that string should not be freed or modified by the caller.</p>
<p>The <b>munge_ctx_set</b>() function sets the value for the option <i>opt</i> associated with the MUNGE context <i>ctx</i>, using the value of the subsequent argument.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>munge_ctx_create</b>() and <b>munge_ctx_copy</b>() functions return a newly allocated MUNGE context, or NULL on error.</p>
<p>The <b>munge_ctx_strerror</b>() function returns a pointer to a NUL-terminated constant text string, or NULL if no error condition exists. This string should not be freed or modified by the caller.</p>
<p>The <b>munge_ctx_get</b>() and <b>munge_ctx_set</b>() functions return <b>EMUNGE_SUCCESS</b> on success, or a MUNGE error number otherwise.</p>
 <h2>CONTEXT OPTIONS</h2>
<p>The following context options can be queried via <b>munge_ctx_get</b>() or specified via <b>munge_ctx_set</b>(). The type following each enumeration is the variable type used for the subsequent argument in <b>munge_ctx_set</b>(), or the variable type of a pointer used for the subsequent argument in <b>munge_ctx_get</b>().</p>
<dl> 
<dt><b>MUNGE_OPT_CIPHER_TYPE</b> , <i>int</i></dt> 
<dd>Get or set the cipher type (see <b>CIPHER TYPES</b>).</dd> 
<dt><b>MUNGE_OPT_MAC_TYPE</b> , <i>int</i></dt> 
<dd>Get or set the MAC type (see <b>MAC TYPES</b>).</dd> 
<dt><b>MUNGE_OPT_ZIP_TYPE</b> , <i>int</i></dt> 
<dd>Get or set the compression type (see <b>COMPRESSION TYPES</b>).</dd> 
<dt><b>MUNGE_OPT_REALM</b> , <i>char *</i></dt> 
<dd>Get or set the security realm, where the <i>char *</i> type is a NUL-terminated character string. The string returned by <b>munge_ctx_get</b>() should not be freed or modified by the caller. <b>NOT CURRENTLY SUPPORTED</b>.</dd> 
<dt><b>MUNGE_OPT_TTL</b> , <i>int</i></dt> 
<dd>Get or set the time-to-live (in seconds) (see <b>TTL TYPES</b>). This value controls how long the credential is valid once it has been encoded.</dd> 
<dt><b>MUNGE_OPT_ADDR4</b> , <i>struct in_addr</i></dt> 
<dd>Get the IPv4 address of the host where the credential was encoded. This option cannot be explicitly set.</dd> 
<dt><b>MUNGE_OPT_ENCODE_TIME</b> , <i>time_t</i></dt> 
<dd>Get the time (in seconds since the epoch) at which the credential was encoded. This option cannot be explicitly set.</dd> 
<dt><b>MUNGE_OPT_DECODE_TIME</b> , <i>time_t</i></dt> 
<dd>Get the time (in seconds since the epoch) at which the credential was decoded. This option cannot be explicitly set.</dd> 
<dt><b>MUNGE_OPT_SOCKET</b> , <i>char *</i></dt> 
<dd>Get or set the local domain socket for connecting with <b>munged</b>, where the <i>char *</i> type is a NUL-terminated character string. The string returned by <b>munge_ctx_get</b>() should not be freed or modified by the caller.</dd> 
<dt><b>MUNGE_OPT_UID_RESTRICTION</b> , <i>uid_t</i></dt> 
<dd>Get or set the UID allowed to decode the credential (see <b>UID &amp; GID</b> <b>TYPES</b>). This value will be matched against the effective user ID of the process requesting the credential decode.</dd> 
<dt><b>MUNGE_OPT_GID_RESTRICTION</b> , <i>gid_t</i></dt> 
<dd>Get or set the GID allowed to decode the credential (see <b>UID &amp; GID</b> <b>TYPES</b>). This value will be matched against the effective group ID of the process requesting the credential decode, as well as each supplementary group of which the effective user ID of that process is a member.  </dd>
</dl> <h2>CIPHER TYPES</h2>
<p>Credentials can be encrypted using the secret key shared by all <b>munged</b> daemons within a security realm. Anyone having access to this key can use it to decrypt a credential, thereby bypassing any restrictions being imposed by <b>munged</b>.</p>
<dl> 
<dt><b>MUNGE_CIPHER_NONE</b></dt> 
<dd>Specify that encryption is to be disabled.</dd> 
<dt><b>MUNGE_CIPHER_DEFAULT</b></dt> 
<dd>Specify the default according to the <b>munged</b> configuration.</dd> 
<dt><b>MUNGE_CIPHER_BLOWFISH</b></dt> 
<dd>Specify the Blowfish cipher designed by Bruce Schneier. This cipher has a 64-bit block-size and a variable key length. MUNGE uses it with a 128-bit key in CBC mode. It is a fast block cipher but suffers from a slow key setup time. Consequently, it underperforms when generating small credentials.</dd> 
<dt><b>MUNGE_CIPHER_CAST5</b></dt> 
<dd>Specify the CAST5 cipher designed by Carlisle Adams and Stafford Tavares. This cipher has a 64-bit block-size and a variable key length. MUNGE uses it with a 128-bit key in CBC mode.</dd> 
<dt><b>MUNGE_CIPHER_AES128</b></dt> 
<dd>Specify the AES (Advanced Encryption Standard) cipher, also known as Rijndael. It was designed by Joan Daemen and Vincent Rijmen. This cipher has a 128-bit block-size and a key length of 128, 192, or 256 bits. MUNGE uses it here with a 128-bit key in CBC mode.</dd> 
<dt><b>MUNGE_CIPHER_AES256</b></dt> 
<dd>Specify the AES (Advanced Encryption Standard) cipher, also known as Rijndael. It was designed by Joan Daemen and Vincent Rijmen. This cipher has a 128-bit block-size and a key length of 128, 192, or 256 bits. MUNGE uses it here with a 256-bit key in CBC mode. Currently, <b>MUNGE_CIPHER_AES256</b> requires the use of <b>MUNGE_MAC_SHA256</b>.  </dd>
</dl> <h2>MAC TYPES</h2>
<p>The message authentication code (MAC) is a required component of the credential; consequently, it cannot be disabled.</p>
<dl> 
<dt><b>MUNGE_MAC_DEFAULT</b></dt> 
<dd>Specify the default according to the <b>munged</b> configuration.</dd> 
<dt><b>MUNGE_MAC_MD5</b></dt> 
<dd>Specify the MD5 algorithm designed by Ron Rivest and published in 1991. This algorithm has a 128-bit message digest. In 2004, a successful collision attack against MD5 was demonstrated. In 2009, a theoretical pre-image attack against MD5 was published. Consequently, use of MD5 is not recommended due to its lower security margin.</dd> 
<dt><b>MUNGE_MAC_SHA1</b></dt> 
<dd>Specify the SHA-1 algorithm designed by the National Security Agency and published in 1995; this is the successor to the original Secure Hash Algorithm (now called SHA-0) published in 1993. This algorithm has a 160-bit message digest. In 2005, successful collision attacks were demonstrated against SHA-1. In 2017, a successful identical-prefix collision attack (SHAttered) was announced. In 2020, a successful chosen-prefix collision attack (SHA-1 is a Shambles) was announced. Since a pre-image attack has not yet been demonstrated, SHA-1 should still be safe to use within MUNGE; however, use of a SHA-2 hash function (such as SHA-256 or SHA-512) should be preferred.</dd> 
<dt><b>MUNGE_MAC_RIPEMD160</b></dt> 
<dd>Specify the RIPEMD-160 (RACE Integrity Primitives Evaluation Message Digest) algorithm designed in Europe by Hans Dobbertin, Antoon Bosselaers, and Bart Preneel, and published in 1996. This algorithm has a 160-bit message digest. It is somewhat less popular than SHA-1 and correspondingly less well studied. While slower than SHA-1, it is believed to have a slightly better security margin.</dd> 
<dt><b>MUNGE_MAC_SHA256</b></dt> 
<dd>Specify the SHA-256 algorithm designed by the National Security Agency and published in 2002; this is one of the SHA-2 variants in the Secure Hash Algorithm family. This algorithm has a 256-bit message digest. In 2006, NIST began encouraging the use of the SHA-2 family of hash functions for all new applications and protocols.</dd> 
<dt><b>MUNGE_MAC_SHA512</b></dt> 
<dd>Specify the SHA-512 algorithm designed by the National Security Agency and published in 2002; this is one of the SHA-2 variants in the Secure Hash Algorithm family. This algorithm has a 512-bit message digest. In 2006, NIST began encouraging the use of the SHA-2 family of hash functions for all new applications and protocols.  </dd>
</dl> <h2>COMPRESSION TYPES</h2>
<p>If a compression type is specified, a payload-bearing credential will be compressed accordingly. However, if the resulting compressed data is larger than the original uncompressed data, the uncompressed data will be restored and compression will be disabled for that credential.</p>
<dl> 
<dt><b>MUNGE_ZIP_NONE</b></dt> 
<dd>Specify that compression is to be disabled. This is the recommended setting unless there is a payload of sufficient size to compress.</dd> 
<dt><b>MUNGE_ZIP_DEFAULT</b></dt> 
<dd>Specify the default according to the <b>munged</b> configuration.</dd> 
<dt><b>MUNGE_ZIP_BZLIB</b></dt> 
<dd>Specify the bzip2 library developed by Julian Seward. This is slower and uses more memory, but generally gets better compression on larger payloads.</dd> 
<dt><b>MUNGE_ZIP_ZLIB</b></dt> 
<dd>Specify the zlib library developed by Jean-loup Gailly and Mark Adler. This is faster and uses less memory, but gets pretty good compression nonetheless.  </dd>
</dl> <h2>TTL TYPES</h2>
<p>The time-to-live value specifies the number of seconds after the encode-time that the credential is considered valid. In addition to specifying an integer value, the following types are available.</p>
<dl> 
<dt><b>MUNGE_TTL_MAXIMUM</b></dt> 
<dd>Specify the maximum allowed by the <b>munged</b> configuration.</dd> 
<dt><b>MUNGE_TTL_DEFAULT</b></dt> 
<dd>Specify the default according to the <b>munged</b> configuration.  </dd>
</dl> <h2>UID &amp; GID TYPES</h2>
<p>The UID and GID restrictions can be used to restrict the decoding of the credential based on the effective user and group ID of the requesting process. In addition to specifying an integer value, the following types are available.</p>
<dl> 
<dt><b>MUNGE_UID_ANY</b></dt> 
<dd>Specify that no UID restriction is to take effect; this is the default behavior.</dd> 
<dt><b>MUNGE_GID_ANY</b></dt> 
<dd>Specify that no GID restriction is to take effect; this is the default behavior.  </dd>
</dl> <h2>ERRORS</h2>
<p>Refer to <b><a href="/docs/linux/man/3-munge/">munge</a></b>(3) for a complete list of errors.</p>
 <h2>EXAMPLE</h2>
<p>The following example program illustrates the use of the MUNGE context to query the location of the <b>munged</b> domain socket.</p>

<pre>#include &lt;stdio.h&gt;                      /* for printf() */
#include &lt;stdlib.h&gt;                     /* for exit() */
#include &lt;munge.h&gt;

int
main (int argc, char *argv[])
{
    munge_ctx_t  ctx;
    munge_err_t  err;
    char        *str;

    if (!(ctx = munge_ctx_create ())) {
        fprintf (stderr, &quot;ERROR: Unable to create MUNGE context\n&quot;);
        exit (1);
    }
    err = munge_ctx_get (ctx, MUNGE_OPT_SOCKET, &amp;str);

    if (err != EMUNGE_SUCCESS) {
        fprintf (stderr, &quot;ERROR: %s\n&quot;, munge_ctx_strerror (ctx));
        exit (1);
    }
    printf (&quot;socket=%s\n&quot;, str);
    /*
     *  Note that 'str' is not to be free()d since
     *    it points to a string within the 'ctx'.
     */
    munge_ctx_destroy (ctx);
    exit (0);
}</pre>
 <h2>NOTES</h2>
<p>Abandoning a new or copied MUNGE context without destroying it will result in a memory leak.</p>
<p>The context passed to <b>munge_encode</b>() is treated read-only except for the error message that is set when an error is returned. The context passed to <b>munge_decode</b>() is set according to the context used to encode the credential; however, on error, its settings may be in a state which is invalid for encoding. Consequently, separate contexts should be used for encoding and decoding.</p>
<p>A context should not be shared between threads unless it is protected by a mutex; however, a better alternative is to use a separate context (or two) for each thread, either by creating a new one via <b>munge_ctx_create</b>() or copying an existing one via <b>munge_ctx_copy</b>().</p>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2024 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2002-2007 The Regents of the University of California.</p>
<p>MUNGE is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Additionally for the MUNGE library (libmunge), you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-munge/">munge</a></b>(1), <b><a href="/docs/linux/man/1-remunge/">remunge</a></b>(1), <b><a href="/docs/linux/man/1-unmunge/">unmunge</a></b>(1), <b><a href="/docs/linux/man/3-munge/">munge</a></b>(3), <b><a href="/docs/linux/man/3-munge_enum/">munge_enum</a></b>(3), <b><a href="/docs/linux/man/7-munge/">munge</a></b>(7), <b><a href="/docs/linux/man/8-munged/">munged</a></b>(8), <b>mungekey</b>(8).</p>
<p><b>https://github.com/dun/munge</b></p>
