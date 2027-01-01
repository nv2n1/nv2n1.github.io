---
title: "libinnauth(3)"
name: "libinnauth"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libinnauth/"
description: "libinnauth – Routines for writing nnrpd resolvers and authenticators"
---

<p>libinnauth – Routines for writing nnrpd resolvers and authenticators</p> <h2>SYNOPSIS</h2>
<pre><code>    #include "libinnauth.h"
    struct res_info {
        struct sockaddr *client;
        struct sockaddr *local;
        char *clienthostname;
    };
    struct auth_info {
        char *username;
        char *password;
    };
    struct auth_info *get_auth_info(FILE *);
    struct res_info  *get_res_info (FILE *);
    void free_auth_info(struct auth_info*);
    void free_res_info (struct res_info*);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide a convenient C frontend to the nnrpd external authentication interface documented in <i>doc/external-auth</i>. Use of this library is <b>not</b> required; in particular, external resolvers and authenticators written in languages other than C will need to implement the necessary functionality themselves.</p>
<p>The get_auth_info() and get_res_info() functions allocate sufficient memory for a <b>struct auth_info</b> or <b>struct res_info</b> and any necessary fields, and return a pointer to the struct with the fields filled in from information supplied by nnrpd (the <b>FILE*</b> parameter generally should be &quot;stdin&quot;). Both functions return NULL on error. The caller is responsible for deallocating the memory by using the functions below.</p>
<p>The string fields of both structs are straightforward. The <b>client</b> and <b>local</b> fields of <b>struct res_info</b> actually point to instances of <b>struct sockaddr_in</b> (or <b>struct sockaddr_in6</b> if IPv6 support is compiled in).</p>
<p>The free_auth_info() and free_res_info() functions free the struct passed in as argument and all necessary fields.</p> <h2>BUGS</h2>
<p>In many cases, nnrpd provides more information than is normally useful (for example, even when calling an authenticator, the resolver information is often provided.) On the other hand, in certain cases it provides less information than might be expected (for example, if nnrpd is reading from stdin rather than a socket). The implementation is capable of handling at least the first of these issues, but that functionality is not exposed in the interface.</p>
<p>At present, <i>libinnauth.h</i> and its implementation are located in <i>authprogs/</i>; perhaps they should be moved to <i>include/</i> and <i>lib/</i>, respectively?</p> <h2>HISTORY</h2>
<p>Written by Jeffrey M. Vinocur &lt;jeff@litech.org&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5), <i>doc/external-auth</i></p>
