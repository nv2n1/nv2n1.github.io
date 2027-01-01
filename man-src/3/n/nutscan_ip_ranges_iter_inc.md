---
title: "nutscan_ip_ranges_iter_inc(3)"
name: "nutscan_ip_ranges_iter_inc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_ip_ranges_iter_inc/"
description: "nutscan_ip_ranges_iter_inc – Proceed with iteration of an IP address range using a `nutscan_ip_range_list_iter_t` structure."
---

<p>nutscan_ip_ranges_iter_inc – Proceed with iteration of an IP address range using a `nutscan_ip_range_list_iter_t` structure.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        char * nutscan_ip_ranges_iter_inc(nutscan_ip_range_list_iter_t *irliter);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_ip_ranges_iter_inc()</b> function can walk an iterator from the specified nutscan_ip_range_list_iter_t helper object, prepared by <b>nutscan_ip_ranges_iter_init</b>(3) from a nutscan_ip_range_list_t structure.</p>
<p>This function skips work if:</p>

<p>•the structure pointer is NULL (NULL is returned);</p>

<p>•the structure pointer’s ip_range list is NULL (NULL is returned),</p>

<p>•the structure pointer’s ip_range_iter pointer is NULL (NULL is returned).</p>
<p>Returns the next IP address from the currently iterated registered IP address range, or switches iteration to the next range if no addresses remained in the current one. The caller SHOULD NOT free this string while iterating.</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-ip.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b>nutscan_init_ip_ranges</b>(3), <b>nutscan_free_ip_ranges</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3), <b>nutscan_ip_ranges_iter_init</b>(3)</p>
