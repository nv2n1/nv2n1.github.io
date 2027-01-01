---
title: "munge_strerror(3)"
name: "munge_strerror"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munge_strerror/"
description: "munge_encode, munge_decode, munge_strerror – MUNGE core functions"
---

<p>munge_encode, munge_decode, munge_strerror – MUNGE core functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;munge.h&gt;
munge_err_t munge_encode (char **cred, munge_ctx_t ctx,
                          const void *buf, int len);
munge_err_t munge_decode (const char *cred, munge_ctx_t ctx,
                          void **buf, int *len, uid_t *uid, gid_t *gid);
const char * munge_strerror (munge_err_t e);
cc `pkg-config --cflags --libs munge` -o foo foo.c</code></pre><h2>DESCRIPTION</h2>
<p>The <b>munge_encode</b>() function creates a credential contained in a NUL-terminated base64 string. A payload specified by a buffer <i>buf</i> of length <i>len</i> can be encapsulated in as well. If the MUNGE context <i>ctx</i> is NULL, the default context will be used. A pointer to the resulting credential is returned via <i>cred</i>; on error, it is set to NULL. The caller is responsible for freeing the memory referenced by <i>cred</i>.</p>
<p>The <b>munge_decode</b>() function validates the NUL-terminated credential <i>cred</i>. If the MUNGE context <i>ctx</i> is not NULL, it will be set to that used to encode the credential. If <i>buf</i> and <i>len</i> are not NULL, memory will be allocated for the encapsulated payload, <i>buf</i> will be set to point to this data, and <i>len</i> will be set to its length. An additional NUL character will be appended to this payload data but not included in its length. If no payload exists, <i>buf</i> will be set to NULL and <i>len</i> will be set to 0. For certain errors (i.e., <b>EMUNGE_CRED_EXPIRED</b>, <b>EMUNGE_CRED_REWOUND</b>, <b>EMUNGE_CRED_REPLAYED</b>), payload memory will still be allocated if necessary. The caller is responsible for freeing the memory referenced by <i>buf</i>. If <i>uid</i> or <i>gid</i> is not NULL, they will be set to the UID/GID of the process that created the credential.</p>
<p>The <b>munge_strerror</b>() function returns a descriptive text string describing the MUNGE error number <i>e</i>.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>munge_encode</b>() and <b>munge_decode</b>() functions return <b>EMUNGE_SUCCESS</b> on success, or a MUNGE error otherwise. If a MUNGE context was used, it may contain a more detailed error message accessible via <b>munge_ctx_strerror</b>().</p>
<p>The <b>munge_strerror</b>() function returns a pointer to a NUL-terminated constant text string; this string should not be freed or modified by the caller.</p>
 <h2>ERRORS</h2>
<dl> 
<dt><b>EMUNGE_SUCCESS</b></dt> 
<dd>Success.</dd> 
<dt><b>EMUNGE_SNAFU</b></dt> 
<dd>Internal error.</dd> 
<dt><b>EMUNGE_BAD_ARG</b></dt> 
<dd>Invalid argument.</dd> 
<dt><b>EMUNGE_BAD_LENGTH</b></dt> 
<dd>Exceeded the maximum message length as specified by the <b>munged</b> configuration.</dd> 
<dt><b>EMUNGE_OVERFLOW</b></dt> 
<dd>Exceeded the maximum length of a buffer.</dd> 
<dt><b>EMUNGE_NO_MEMORY</b></dt> 
<dd>Unable to allocate the requisite memory.</dd> 
<dt><b>EMUNGE_SOCKET</b></dt> 
<dd>Unable to communicate with the daemon on the domain socket.</dd> 
<dt><b>EMUNGE_BAD_CRED</b></dt> 
<dd>The credential does not match the specified format.</dd> 
<dt><b>EMUNGE_BAD_VERSION</b></dt> 
<dd>The credential contains an unsupported version number.</dd> 
<dt><b>EMUNGE_BAD_CIPHER</b></dt> 
<dd>The credential contains an unsupported cipher type.</dd> 
<dt><b>EMUNGE_BAD_MAC</b></dt> 
<dd>The credential contains an unsupported MAC type.</dd> 
<dt><b>EMUNGE_BAD_ZIP</b></dt> 
<dd>The credential contains an unsupported compression type.</dd> 
<dt><b>EMUNGE_BAD_REALM</b></dt> 
<dd>The credential contains an unrecognized security realm.</dd> 
<dt><b>EMUNGE_CRED_INVALID</b></dt> 
<dd>The credential is invalid. This means the credential could not be successfully decoded. More than likely, the secret keys on the encoding and decoding hosts do not match. Another possibility is that the credential has been altered since it was encoded.</dd> 
<dt><b>EMUNGE_CRED_EXPIRED</b></dt> 
<dd>The credential has expired. This means more than TTL seconds have elapsed since the credential was encoded. Another possibility is that the clocks on the encoding and decoding hosts are out of sync.</dd> 
<dt><b>EMUNGE_CRED_REWOUND</b></dt> 
<dd>The credential appears to have been encoded at some point in the future. This means the clock on the decoding host is slower than that of the encoding host by more than the allowable clock skew. More than likely, the clocks on the encoding and decoding hosts are out of sync.</dd> 
<dt><b>EMUNGE_CRED_REPLAYED</b></dt> 
<dd>The credential has been previously decoded on this host.</dd> 
<dt><b>EMUNGE_CRED_UNAUTHORIZED</b></dt> 
<dd>The client is not authorized to decode the credential based upon the effective user and/or group ID of the process.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The following example program illustrates the use of a MUNGE credential to ascertain the effective user and group ID of the encoding process.</p>

<pre>#include &lt;stdio.h&gt;                      /* for printf() */
#include &lt;stdlib.h&gt;                     /* for exit() &amp; free() */
#include &lt;unistd.h&gt;                     /* for uid_t &amp; gid_t */
#include &lt;munge.h&gt;

int
main (int argc, char *argv[])
{
    char        *cred;
    munge_err_t  err;
    uid_t        uid;
    gid_t        gid;

    err = munge_encode (&amp;cred, NULL, NULL, 0);

    if (err != EMUNGE_SUCCESS) {
        fprintf (stderr, &quot;ERROR: %s\n&quot;, munge_strerror (err));
        exit (1);
    }
    err = munge_decode (cred, NULL, NULL, NULL, &amp;uid, &amp;gid);

    if (err != EMUNGE_SUCCESS) {
        fprintf (stderr, &quot;ERROR: %s\n&quot;, munge_strerror (err));
        exit (1);
    }
    printf (&quot;uid=%d gid=%d\n&quot;, uid, gid);
    free (cred);
    exit (0);
}</pre>
 <h2>NOTES</h2>
<p>Both <b>munge_encode</b>() and <b>munge_decode</b>() may allocate memory that the caller is responsible for freeing. Failure to do so will result in a memory leak.</p>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2024 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2002-2007 The Regents of the University of California.</p>
<p>MUNGE is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Additionally for the MUNGE library (libmunge), you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-munge/">munge</a></b>(1), <b><a href="/docs/linux/man/1-remunge/">remunge</a></b>(1), <b><a href="/docs/linux/man/1-unmunge/">unmunge</a></b>(1), <b><a href="/docs/linux/man/3-munge_ctx/">munge_ctx</a></b>(3), <b><a href="/docs/linux/man/3-munge_enum/">munge_enum</a></b>(3), <b><a href="/docs/linux/man/7-munge/">munge</a></b>(7), <b><a href="/docs/linux/man/8-munged/">munged</a></b>(8), <b>mungekey</b>(8).</p>
<p><b>https://github.com/dun/munge</b></p>
