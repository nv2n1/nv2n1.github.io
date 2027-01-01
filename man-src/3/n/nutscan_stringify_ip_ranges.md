---
title: "nutscan_stringify_ip_ranges(3)"
name: "nutscan_stringify_ip_ranges"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_stringify_ip_ranges/"
description: "nutscan_stringify_ip_ranges – Collect contents of a `nutscan_ip_range_list_t` structure into a string buffer that can be further printed into logs."
---

<p>nutscan_stringify_ip_ranges – Collect contents of a `nutscan_ip_range_list_t` structure into a string buffer that can be further printed into logs.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        const char * nutscan_stringify_ip_ranges(nutscan_ip_range_list_t *irl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_stringify_ip_ranges()</b> function can walk a nutscan_ip_range_list_t structure to report its contents: count of list items, and a comma-separated listing with each item as a single token (if start_ip==end_ip in that range) or a range as start_ip .. end_ip.</p>
<p>Returns a pointer to internal statically allocated buffer which would be overwritten by subsequent calls, but does not have to be freed by caller.</p>

<p><br/>
<b>Warning</b></p><p>Callers should use semaphores if accessing this function in multi-thread context!</p>
 <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-ip.h</i> file.</p> <h2>SEE ALSO</h2>
<p><b>nutscan_free_ip_ranges</b>(3), <b>nutscan_add_ip_range</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3), <b>nutscan_ip_ranges_iter_init</b>(3), <b>nutscan_ip_ranges_iter_inc</b>(3)</p>
