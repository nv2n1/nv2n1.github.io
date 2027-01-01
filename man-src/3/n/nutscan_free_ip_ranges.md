---
title: "nutscan_free_ip_ranges(3)"
name: "nutscan_free_ip_ranges"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_free_ip_ranges/"
description: "nutscan_free_ip_ranges – Free contents of a `nutscan_ip_range_list_t` structure populated (and optionally created) by `nutscan_init_ip_ranges()` and, more importantly, filled by a series of `nutscan_add_ip_range()`..."
---

<p>nutscan_free_ip_ranges – Free contents of a `nutscan_ip_range_list_t` structure populated (and optionally created) by `nutscan_init_ip_ranges()` and, more importantly, filled by a series of `nutscan_add_ip_range()` calls.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        void nutscan_free_ip_ranges(nutscan_ip_range_list_t *irl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_free_ip_ranges()</b> function can free a nutscan_ip_range_list_t structure. Doing so, it frees the whole linked list of nutscan_ip_range_t entries, and zeroes out helper properties.</p>
<p>The structure itself is not freed (as it can be a statically allocated variable on the stack), and can be re-used for a new list if needed.</p>
<p>The caller must ultimately free the structure object if it was allocated dynamically (e.g. by originally calling nutscan_init_ip_ranges(NULL)).</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-ip.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b>nutscan_init_ip_ranges</b>(3), <b>nutscan_add_ip_range</b>(3), <b>nutscan_stringify_ip_ranges</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3), <b>nutscan_ip_ranges_iter_init</b>(3), <b>nutscan_ip_ranges_iter_inc</b>(3)</p>
