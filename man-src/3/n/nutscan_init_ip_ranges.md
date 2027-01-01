---
title: "nutscan_init_ip_ranges(3)"
name: "nutscan_init_ip_ranges"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_init_ip_ranges/"
description: "nutscan_init_ip_ranges – Initialize contents of a `nutscan_ip_range_list_t` structure (and optionally create one in the first place)."
---

<p>nutscan_init_ip_ranges – Initialize contents of a `nutscan_ip_range_list_t` structure (and optionally create one in the first place).</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        nutscan_ip_range_list_t * nutscan_init_ip_ranges(nutscan_ip_range_list_t *irl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_init_ip_ranges()</b> function can prepare a nutscan_ip_range_list_t structure by zeroing out its fields. If the argument is NULL, the structure is dynamically allocated. Either way, a pointer to it is returned.</p>
<p>A structure passed by caller is not assumed to have any valid contents to free, as it may have garbage from stack after allocation.</p>
<p>The caller must free the contents of the structure after completing its use by calling nutscan_free_ip_ranges (after which the structure can be re-used), and explicitly free() the structure object itself if it was allocated dynamically (e.g. by originally calling nutscan_init_ip_ranges(NULL)).</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-ip.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b>nutscan_free_ip_ranges</b>(3), <b>nutscan_add_ip_range</b>(3), <b>nutscan_stringify_ip_ranges</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3), <b>nutscan_ip_ranges_iter_init</b>(3), <b>nutscan_ip_ranges_iter_inc</b>(3)</p>
