---
title: "KEYCTL_DH_COMPUTE(2)"
name: "keyctl_dh_compute"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_dh_compute/"
description: "KEYCTL_DH_COMPUTE – compute a Diffie-Hellman shared secret or public key"
---

<p>KEYCTL_DH_COMPUTE – compute a Diffie-Hellman shared secret or public key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(size_t n;
             SYS_keyctl, KEYCTL_DH_COMPUTE,
             struct keyctl_dh_params *dh_params,
             char buf[n], size_t n,
             struct keyctl_kdf_params *_Nullable kdf_params);</code></pre><h2>DESCRIPTION</h2>
<p>Compute a Diffie-Hellman shared secret or public key, optionally applying key derivation function (KDF) to the result.</p>
<p>The <i>dh_params</i> argument is a pointer to a set of parameters containing serial numbers for three <i>&quot;user&quot;</i> keys used in the Diffie-Hellman calculation, packaged in a structure of the following form:</p>

<pre>struct keyctl_dh_params {
    int32_t private; /* The local private key */
    int32_t prime; /* The prime, known to both parties */
    int32_t base;  /* The base integer: either a shared
                      generator or the remote public key */
};
</pre><p>Each of the three keys specified in this structure must grant the caller <i>read</i> permission. The payloads of these keys are used to calculate the Diffie-Hellman result as:</p>

<pre>base ^ private mod prime
</pre><p>If the base is the shared generator, the result is the local public key. If the base is the remote public key, the result is the shared secret.</p>
<p>The <i>buf</i> argument points to a buffer where the result of the calculation is placed. The size of that buffer is specified in <i>n</i>.</p>
<p>The buffer must be large enough to accommodate the output data, otherwise an error is returned. If <i>n</i> is specified zero, in which case the buffer is not used and the operation returns the minimum required buffer size (i.e., the length of the prime).</p>
<p>Diffie-Hellman computations can be performed in user space, but require a multiple-precision integer (MPI) library. Moving the implementation into the kernel gives access to the kernel MPI implementation, and allows access to secure or acceleration hardware.</p>
<p>Adding support for DH computation to the <b>keyctl</b>() system call was considered a good fit due to the DH algorithm's use for deriving shared keys; it also allows the type of the key to determine which DH implementation (software or hardware) is appropriate.</p>
<p>If the <i>kdf_params</i> argument is <b>NULL</b>, then the DH result itself is returned. Otherwise (since Linux 4.12), it is a pointer to a structure which specifies parameters of the KDF operation to be applied:</p>

<pre>struct keyctl_kdf_params {
    char *hashname;     /* Hash algorithm name */
    char *otherinfo;    /* SP800-56A OtherInfo */
    __u32 otherinfolen; /* Length of otherinfo data */
    __u32 __spare[8];   /* Reserved */
};
</pre><p>The <i>hashname</i> field is a null-terminated string which specifies a hash name (available in the kernel's crypto API; the list of the hashes available is rather tricky to observe; please refer to the <a href="https://www.kernel.org/doc/html/latest/crypto/architecture.html">&quot;Kernel Crypto API Architecture&quot;</a> documentation for the information regarding how hash names are constructed and your kernel's source and configuration regarding what ciphers and templates with type <b>CRYPTO_ALG_TYPE_SHASH</b> are available) to be applied to DH result in KDF operation.</p>
<p>The <i>otherinfo</i> field is an <i>OtherInfo</i> data as described in SP800-56A section 5.8.1.2 and is algorithm-specific. This data is concatenated with the result of DH operation and is provided as an input to the KDF operation. Its size is provided in the <i>otherinfolen</i> field and is limited by <b>KEYCTL_KDF_MAX_OI_LEN</b> constant that defined in <i>security/keys/internal.h</i> to a value of 64.</p>
<p>The <b>__spare</b> field is currently unused. It was ignored until Linux 4.13 (but still should be user-addressable since it is copied to the kernel), and should contain zeros since Linux 4.13.</p>
<p>The KDF implementation complies with SP800-56A as well as with SP800-108 (the counter KDF).</p>
<p>This operation is exposed by <i>libkeyutils</i> (from <i>libkeyutils</i> 1.5.10 onwards) via the functions <b>keyctl_dh_compute</b>(3) and <b>keyctl_dh_compute_alloc</b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, the number of bytes copied to the buffer, or, if <i>n</i> is 0, the required buffer size.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>There was an error during crypto module initialization.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>One of the following has failed:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>copying of the <i>struct keyctl_dh_params</i>, provided in the <i>dh_params</i> argument, from user space;</dd> 
<dt>•</dt> 
<dd>copying of the <i>struct keyctl_kdf_params</i>, provided in the non-NULL <i>kdf_params</i> argument, from user space (in case kernel supports performing KDF operation on DH operation result);</dd> 
<dt>•</dt> 
<dd>copying of data pointed by the <i>hashname</i> field of the <i>struct keyctl_kdf_params</i> from user space;</dd> 
<dt>•</dt> 
<dd>copying of data pointed by the <i>otherinfo</i> field of the <i>struct keyctl_kdf_params</i> from user space if the <i>otherinfolen</i> field was nonzero;</dd> 
<dt>•</dt> 
<dd>copying of the result to user space.</dd>
</dl> <dl> 
<dt><b>EINVAL</b> (before Linux 4.12)</dt> 
<dd>Argument <i>kdf_params</i> was non-NULL.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The digest size of the hashing algorithm supplied is zero.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The buffer size provided is not enough to hold the result. Provide 0 as a buffer size in order to obtain the minimum buffer size.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The hash name provided in the <i>hashname</i> field of the <i>struct keyctl_kdf_params</i> pointed by <i>kdf_params</i> argument is too big (the limit is implementation-specific and varies between kernel versions, but it is deemed big enough for all valid algorithm names).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>__spare</i> field of the <i>struct keyctl_kdf_params</i> provided in the <i>kdf_params</i> argument contains nonzero values.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>The buffer length exceeds <b>KEYCTL_KDF_MAX_OUTPUT_LEN</b> (which is 1024 currently) or the <i>otherinfolen</i> field of the <i>struct keyctl_kdf_parms</i> passed in <i>kdf_params</i> exceeds <b>KEYCTL_KDF_MAX_OI_LEN</b> (which is 64 currently).</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The hashing algorithm specified in the <i>hashname</i> field of the <i>struct keyctl_kdf_params</i> pointed by <i>kdf_params</i> argument hasn't been found.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The initialization of crypto modules has timed out.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.7.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b>keyctl_dh_compute</b>(3), <b>keyctl_dh_compute_alloc</b>(3), <b>keyctl_dh_compute_kdf</b>(3)</p>
