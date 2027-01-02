---
title: "cl_get_lock(3)"
name: "cl_get_lock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_get_lock/"
description: "cl_get_lock – Create Cancel-Lock with libcanlock"
---

<p>cl_get_lock – Create Cancel-Lock with libcanlock</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcanlock-3/canlock.h&gt;
char *cl_get_lock(cl_hash_version hash,
                  const unsigned char *sec, size_t sec_len,
                  const unsigned char *msg, size_t msg_len);</code></pre><p>Supported values for hash (by version 3.0.0 of libcanlock): CL_SHA1 CL_SHA224 CL_SHA256 CL_SHA384 CL_SHA512</p><h2>DESCRIPTION</h2>
<p>The <b>cl_get_lock</b>() function creates a &lt;c-lock&gt; element according to the algorithm recommended by RFC 8315 in Section 4. The hash algorithm selected for &lt;scheme&gt; is used for the HMAC operation too.</p>
<p>The hash algorithm for &lt;scheme&gt; is selected with <i>hash</i>.</p>
<p>The local secret is specified with <i>sec</i> (<i>sec_len</i> must be set to the length of <i>sec</i>). <br/> The length of the local secret should be at least the length of the hash that was selected for &lt;scheme&gt; (32 octets for SHA256).</p>
<p>The Message-ID of the target article (the one for which the lock is intended) is specified with <i>msg</i> (<i>msg_len</i> must be set to the length of <i>msg</i>).</p>
<p>The Message-ID <i>msg</i> can be prepended with an optional User-ID. The length of the User-ID must be added to <i>msg_len</i>. The User-ID must not contain angle brackets.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion a pointer to the result string is returned. Otherwise, <b>NULL</b> is returned.</p>
<p>On success the caller is responsible to call <b>free</b>() for the pointer returned as result.</p> <h2>AUTHORS</h2>
<p>Dennis Preiser <br/> (Based in part on the implementation from G. J. Andruk for Version 2)</p>
<p>The base64 implementation is written by Kungliga Tekniska Hogskolan (Royal Institute of Technology, Stockholm, Sweden)</p>
<p>The hash algorithms are implemented with code from RFC 6234</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>libcanlock</b> tries to comply with the following standards:</p>
<p>RFC 5537, RFC 6234, RFC 8315</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>cl_clear_secret</b>(3), <b>cl_get_key</b>(3), <b>cl_split</b>(3), <b>cl_verify</b>(3), <b>cl_verify_multi</b>(3), <b>canlock</b>(1)</p>
