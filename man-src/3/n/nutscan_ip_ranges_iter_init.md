---
title: "nutscan_ip_ranges_iter_init(3)"
name: "nutscan_ip_ranges_iter_init"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_ip_ranges_iter_init/"
description: "nutscan_ip_ranges_iter_init – Begin iteration of an IP address range using a `nutscan_ip_range_list_iter_t` structure."
---

<p>nutscan_ip_ranges_iter_init – Begin iteration of an IP address range using a `nutscan_ip_range_list_iter_t` structure.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        char * nutscan_ip_ranges_iter_init(
                nutscan_ip_range_list_iter_t *irliter,
                const nutscan_ip_range_list_t *irl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_ip_ranges_iter_init()</b> function can prepare an iterator from the specified nutscan_ip_range_list_t structure, saving it into the caller-provided nutscan_ip_range_list_iter_t helper object.</p>
<p>Different iterators may be created to walk the same nutscan_ip_range_list_t list from different scans independently, but the list and its contents should not be freed while anyone references it.</p>
<p>This function skips work if:</p>

<p>•the structure pointer is NULL (NULL is returned);</p>

<p>•the structure pointer’s ip_range list is NULL (NULL is returned).</p>
<p>Returns the first IP address from the first registered IP address range. Subsequent addresses can be returned by nutscan_ip_ranges_iter_inc(). The caller SHOULD NOT free this string while iterating.</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-ip.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b>nutscan_init_ip_ranges</b>(3), <b>nutscan_free_ip_ranges</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3), <b>nutscan_ip_ranges_iter_inc</b>(3)</p>
