---
title: "RAND_keep_random_devices_open(3)"
name: "rand_keep_random_devices_open"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_keep_random_devices_open/"
description: "RAND_add, RAND_poll, RAND_seed, RAND_status, RAND_event, RAND_screen, RAND_keep_random_devices_open – add randomness to the PRNG or get its status"
---

<p>RAND_add, RAND_poll, RAND_seed, RAND_status, RAND_event, RAND_screen, RAND_keep_random_devices_open – add randomness to the PRNG or get its status</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rand.h&gt;
 int RAND_status(void);
 int RAND_poll();
 void RAND_add(const void *buf, int num, double randomness);
 void RAND_seed(const void *buf, int num);
 void RAND_keep_random_devices_open(int keep);</code></pre><p>The following functions have been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RAND_event(UINT iMsg, WPARAM wParam, LPARAM lParam);
 void RAND_screen(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions can be used to seed the random generator and to check its seeded state. In general, manual (re-)seeding of the default OpenSSL random generator (<b>RAND_OpenSSL</b>(3)) is not necessary (but allowed), since it does (re-)seed itself automatically using trusted system entropy sources. This holds unless the default RAND_METHOD has been replaced or OpenSSL was built with automatic reseeding disabled, see <b>RAND</b>(7) for more details.</p>
<p><b>RAND_status()</b> indicates whether or not the random generator has been sufficiently seeded. If not, functions such as <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3) will fail.</p>
<p><b>RAND_poll()</b> uses the system's capabilities to seed the random generator using random input obtained from polling various trusted entropy sources. The default choice of the entropy source can be modified at build time, see <b>RAND</b>(7) for more details.</p>
<p><b>RAND_add()</b> mixes the <b>num</b> bytes at <b>buf</b> into the internal state of the random generator. This function will not normally be needed, as mentioned above. The <b>randomness</b> argument is an estimate of how much randomness is contained in <b>buf</b>, in bytes, and should be a number between zero and <b>num</b>. Details about sources of randomness and how to estimate their randomness can be found in the literature; for example [NIST SP 800-90B]. The content of <b>buf</b> cannot be recovered from subsequent random generator output. Applications that intend to save and restore random state in an external file should consider using <b><a href="/docs/linux/man/3-rand_load_file/">RAND_load_file</a></b>(3) instead.</p>
<p>NOTE: In FIPS mode, random data provided by the application is not considered to be a trusted entropy source. It is mixed into the internal state of the RNG as additional data only and this does not count as a full reseed. For more details, see <b>EVP_RAND</b>(7).</p>
<p><b>RAND_seed()</b> is equivalent to <b>RAND_add()</b> with <b>randomness</b> set to <b>num</b>.</p>
<p><b>RAND_keep_random_devices_open()</b> is used to control file descriptor usage by the random seed sources. Some seed sources maintain open file descriptors by default, which allows such sources to operate in a <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) jail without the associated device nodes being available. When the <b>keep</b> argument is zero, this call disables the retention of file descriptors. Conversely, a nonzero argument enables the retention of file descriptors. This function is usually called during initialization and it takes effect immediately. This capability only applies to the default provider.</p>
<p><b>RAND_event()</b> and <b>RAND_screen()</b> are equivalent to <b>RAND_poll()</b> and exist for compatibility reasons only. See HISTORY section below.</p> <h2>RETURN VALUES</h2>
<p><b>RAND_status()</b> returns 1 if the random generator has been seeded with enough data, 0 otherwise.</p>
<p><b>RAND_poll()</b> returns 1 if it generated seed data, 0 otherwise.</p>
<p><b>RAND_event()</b> returns <b>RAND_status()</b>.</p>
<p>The other functions do not return values.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>RAND_egd</b>(3), <b><a href="/docs/linux/man/3-rand_load_file/">RAND_load_file</a></b>(3), <b>RAND</b>(7) <b>EVP_RAND</b>(7)</p> <h2>HISTORY</h2>
<p><b>RAND_event()</b> and <b>RAND_screen()</b> were deprecated in OpenSSL 1.1.0 and should not be used.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
