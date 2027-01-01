---
title: "nutscan_add_ip_range(3)"
name: "nutscan_add_ip_range"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutscan_add_ip_range/"
description: "nutscan_add_ip_range – Add an entry with IP address range (starting and ending addresses) to a `nutscan_ip_range_list_t` structure."
---

<p>nutscan_add_ip_range – Add an entry with IP address range (starting and ending addresses) to a `nutscan_ip_range_list_t` structure.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nut-scan.h&gt;
        /* One IP address range: */
        typedef struct nutscan_ip_range_s {
                char * start_ip;
                char * end_ip;
                struct nutscan_ip_range_s * next;
        } nutscan_ip_range_t;
        /* List of IP address ranges and helper data: */
        typedef struct nutscan_ip_range_list_s {
                nutscan_ip_range_t * ip_ranges;         /* Actual linked list of entries, first entry */
                nutscan_ip_range_t * ip_ranges_last;    /* Pointer to end of list for quicker additions */
                size_t ip_ranges_count;                 /* Counter of added entries */
        } nutscan_ip_range_list_t;
        size_t nutscan_add_ip_range(
                nutscan_ip_range_list_t *irl,
                char * start_ip,
                char * end_ip);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nutscan_add_ip_range()</b> function can create and add a nutscan_ip_range_t entry based on provided inputs to the specified nutscan_ip_range_list_t structure. The resulting amount of entries in the structure is returned, or 0 in case of non-fatal errors.</p>
<p>This function skips work if:</p>

<p>•the structure pointer is NULL (<i>0</i> is returned);</p>

<p>•neither start_ip nor end_ip were provided, i.e. they both have NULL values (current list length from the structure is returned);</p>

<p>•failed to allocate the entry (fatal).</p>
<p>If only one of start_ip or end_ip values was provided (not NULL), a single-address range is created with both addresses set to the same pointer value.</p>
<p>The structure should be initialized before use by nutscan_init_ip_ranges().</p>
<p>The caller must free the contents of the structure after completing its use by calling nutscan_free_ip_ranges() (after which the structure can be re-used for a new list), and explicitly free() the structure object itself if it was allocated dynamically (e.g. by calling nutscan_init_ip_ranges(NULL)).</p> <h2>NOTES</h2>
<p>Technically, the function is currently defined in <i>nutscan-ip.h</i> file.</p>
<p>Currently there are no checks for duplicate or overlapping entries, so the same IP addresses and whole IP address ranges can be added to the list (and would eventually be scanned) many times.</p> <h2>SEE ALSO</h2>
<p><b>nutscan_init_ip_ranges</b>(3), <b>nutscan_free_ip_ranges</b>(3), <b>nutscan_stringify_ip_ranges</b>(3), <b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3), <b>nutscan_ip_ranges_iter_init</b>(3), <b>nutscan_ip_ranges_iter_inc</b>(3)</p>
