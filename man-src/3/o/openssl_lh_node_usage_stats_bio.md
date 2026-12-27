---
title: "OPENSSL_LH_node_usage_stats_bio(3)"
name: "openssl_lh_node_usage_stats_bio"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_lh_node_usage_stats_bio/"
description: "OPENSSL_LH_stats, OPENSSL_LH_node_stats, OPENSSL_LH_node_usage_stats, OPENSSL_LH_stats_bio, OPENSSL_LH_node_stats_bio, OPENSSL_LH_node_usage_stats_bio – LHASH statistics"
---

<p>OPENSSL_LH_stats, OPENSSL_LH_node_stats, OPENSSL_LH_node_usage_stats, OPENSSL_LH_stats_bio, OPENSSL_LH_node_stats_bio, OPENSSL_LH_node_usage_stats_bio – LHASH statistics</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/lhash.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.1, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void OPENSSL_LH_node_stats(LHASH *table, FILE *out);
 void OPENSSL_LH_node_usage_stats(LHASH *table, FILE *out);
 void OPENSSL_LH_node_stats_bio(LHASH *table, BIO *out);
 void OPENSSL_LH_node_usage_stats_bio(LHASH *table, BIO *out);
 void OPENSSL_LH_stats(LHASH *table, FILE *out);
 void OPENSSL_LH_stats_bio(LHASH *table, BIO *out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>LHASH</b> structure records statistics about most aspects of accessing the hash table.</p>
<p><b>OPENSSL_LH_stats()</b> prints out statistics on the size of the hash table and how many entries are in it. For historical reasons, this function also outputs a number of additional statistics, but the tracking of these statistics is no longer supported and these statistics are always reported as zero.</p>
<p><b>OPENSSL_LH_node_stats()</b> prints the number of entries for each 'bucket' in the hash table.</p>
<p><b>OPENSSL_LH_node_usage_stats()</b> prints out a short summary of the state of the hash table. It prints the 'load' and the 'actual load'. The load is the average number of data items per 'bucket' in the hash table. The 'actual load' is the average number of items per 'bucket', but only for buckets which contain entries. So the 'actual load' is the average number of searches that will need to find an item in the hash table, while the 'load' is the average number that will be done to record a miss.</p>
<p><b>OPENSSL_LH_stats_bio()</b>, <b>OPENSSL_LH_node_stats_bio()</b> and <b>OPENSSL_LH_node_usage_stats_bio()</b> are the same as the above, except that the output goes to a <b>BIO</b>.</p>
<p>These functions are deprecated and should no longer be used.</p> <h2>RETURN VALUES</h2>
<p>These functions do not return values.</p> <h2>NOTE</h2>
<p>These calls should be made under a read lock. Refer to &quot;NOTE&quot; in <b>OPENSSL_LH_COMPFUNC</b>(3) for more details about the locks required when using the LHASH data structure.</p> <h2>SEE ALSO</h2>
<p><b>bio</b>(7), <b>OPENSSL_LH_COMPFUNC</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were deprecated in version 3.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
