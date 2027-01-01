---
title: "sg_get_network_io_stats_diff_between(3)"
name: "sg_get_network_io_stats_diff_between"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_network_io_stats_diff_between/"
description: "sg_get_network_io_stats, sg_get_network_io_stats_r, sg_get_network_io_stats_diff, sg_get_network_io_stats_diff_between, sg_free_network_io_stats, sg_network_io_compare_name – get network statistics"
---

<p>sg_get_network_io_stats, sg_get_network_io_stats_r, sg_get_network_io_stats_diff, sg_get_network_io_stats_diff_between, sg_free_network_io_stats, sg_network_io_compare_name – get network statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_network_io_stats *sg_get_network_io_stats
(size_t *entries);
sg_network_io_stats *sg_get_network_io_stats_r
(size_t *entries);
sg_network_io_stats *sg_get_network_io_stats_diff
(size_t *entries);
sg_network_io_stats *sg_get_network_io_stats_diff_between
(const sg_network_io_stats *cur, const sg_network_io_stats *last, size_t *entries);
sg_error sg_free_network_io_stats
(sg_network_iface_stats *data);
int sg_network_io_compare_name
(const void *va, const void *vb);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sg_get_network_io_stats</b> functions provide network interface I/O statistics on a per interface basis. All get- and diff-functions take an optional entries parameter, which points (when given) to a size_t to take the number of returned vector entries.</p>
<p>The <b>sg_get_network_io_stats</b>() and <b>sg_get_network_io_stats_r</b>() functions deliver the I/O-statistics since the interface has been attached to the system. The <b>sg_get_network_io_stats_diff</b>() and <b>sg_get_network_io_stats_diff_between</b>() deliver the difference between two calls of <b>sg_get_network_io_stats</b>() or <b>sg_get_network_io_stats_r</b>(), respectively.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_network_io_stats</td> <td style="border-right-style: solid;">sg_network_io_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_network_io_stats_r</td> <td style="border-right-style: solid;">sg_network_io_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_network_io_stats_diff</td> <td style="border-right-style: solid;">sg_network_io_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_network_io_stats_diff_between</td> <td style="border-right-style: solid;">sg_network_io_stats *</td> <td>caller</td> </tr>
</table>
<p>sg_network_io_stats vectors received from <b>sg_get_network_io_stats_r</b>() or <b>sg_get_network_io_stats_diff_between</b>() must be freed using <b>sg_free_network_io_stats</b>() when not needed any more. The caller is responsible for doing it.</p>
<p>Additionally a support function for <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3) are available: <b>sg_network_io_compare_name</b>().</p>
<p><b>Example</b></p>

<pre>size_t entries;
sg_network_io_stats *network_stats = NULL;
while( NULL != ( network_stats = sg_get_network_io_stats_diff(&amp;entries) ) ) {
    /* sort interface by name */
    qsort( network_stats, entries, sizeof(network_stats[0]), &amp;sg_network_io_compare_name );
    show_network_io_stats( network_stats );
}
        </pre>
<p><b>sg_get_network_io_stats</b> returns the network traffic stored in the kernel which holds the amount of data transferred since device was attached. On some platforms, such as Solaris 7, this value is stored in a 32bit int, so wraps around when it reaches 4GB. Other platforms, such as Solaris 8, hold the value in a 64bit int, which wraps somewhere near 17 million terabytes. The <b>sg_get_network_io_stats_diff</b>() function and the <b>sg_get_network_io_stats_diff_between</b>() function care about these overflows and try to detect overflows when the diff is calculated.</p> <h2>RETURN VALUES</h2>
<p>All network statistics return a pointer to a structure of type sg_network_io_stats.</p>

<pre>typedef struct {
        char *interface_name;
        unsigned long long tx;
        unsigned long long rx;
        unsigned long long ipackets;
        unsigned long long opackets;
        unsigned long long ierrors;
        unsigned long long oerrors;
        unsigned long long collisions;
        time_t systime;
} sg_network_io_stats;
    </pre>
<dl> 
<dt>interface_name</dt> 
<dd>The name known to the operating system. (eg. on linux it might be eth0, on AIX en0 and on FreeBSD fxp0)</dd> 
<dt>tx</dt> 
<dd>The number of bytes transmitted.</dd> 
<dt>rx</dt> 
<dd>The number of bytes received.</dd> 
<dt>ipackets</dt> 
<dd>The number of packets received.</dd> 
<dt>opackets</dt> 
<dd>The number of packets transmitted.</dd> 
<dt>ierrors</dt> 
<dd>The number of receive errors.</dd> 
<dt>oerrors</dt> 
<dd>The number of transmit errors.</dd> 
<dt>collisions</dt> 
<dd>The number of collisions.</dd> 
<dt>systime</dt> 
<dd>The timestamp when the above stats where collected in seconds since epoch or the time period over which tx and rx were transferred.</dd>
</dl> <h2>BUGS</h2>
<p><b>sg_get_network_io_stats_diff</b> and <b>sg_get_network_io_stats_diff_between</b> compare two lists of network interface related I/O statistics. Each entry occurring only in the second list is passed through to the resulting list as if it would have been compared to an entry with all statistic values set to 0. This implies, on the very first call <b>sg_get_network_io_stats_diff</b> will return the same as <b>sg_get_network_io_stats</b>.</p>
<p>On operating systems that hold only 32bits of data there is a problem if the values wrap twice. For example, on Solaris 7 if 9GB is transferred and the operating system wraps at 4GB, the <b>sg_get_network_io_stats_diff</b> function will return 5GB.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
