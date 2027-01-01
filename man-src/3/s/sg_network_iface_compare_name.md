---
title: "sg_network_iface_compare_name(3)"
name: "sg_network_iface_compare_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_network_iface_compare_name/"
description: "sg_get_network_iface_stats, sg_get_network_iface_stats_r, sg_free_network_iface_stats, sg_network_iface_compare_name – get network interface statistics"
---

<p>sg_get_network_iface_stats, sg_get_network_iface_stats_r, sg_free_network_iface_stats, sg_network_iface_compare_name – get network interface statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_network_iface_stats *sg_get_network_iface_stats
(size_t *entries);
sg_network_iface_stats *sg_get_network_iface_stats_r
(size_t *entries);
sg_error sg_free_network_iface_stats
(sg_network_iface_stats *data);
int sg_network_iface_compare_name
(const void *va, const void *vb);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>sg_get_network_iface_stats</b>() and <b>sg_get_network_iface_stats_r</b>() return statistics about the network interfaces in the machine. Specifically, they return the speed of the interface, the duplex state, and whether it is currently up. Both functions take an optional entries parameter, which points (when given) to a size_t to take the number of returned vector entries.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_network_iface_stats</td> <td style="border-right-style: solid;">sg_network_iface_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_network_iface_stats_r</td> <td style="border-right-style: solid;">sg_network_iface_stats *</td> <td>caller</td> </tr>
</table>
<p>The sg_network_iface_stats vectors received from <b>sg_get_network_iface_stats_r</b>() must be freed using <b>sg_free_network_iface_stats</b>() when not needed any more. The caller is responsible for doing it.</p>
<p>Additionally a support function for <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3) in available: <b>sg_network_iface_compare_name</b>().</p>
<p><b>Sort Example</b></p>

<pre>size_t entries;
sg_network_iface_stats *network_iface_stats = NULL;
while( NULL != ( network_iface_stats = sg_get_network_iface_stats(&amp;entries) ) ) {
    /* order entries alphabetically using the mountpoint */
    qsort( network_iface_stats, entries, sizeof(network_iface_stats[0]), &amp;sg_network_iface_compare_name );
    show_network_iface_stats( network_iface_stats );
}
        </pre> <h2>RETURN VALUES</h2>
<p>The <b>sg_get_network_iface_stats</b> returns a pointer to a structure of type sg_network_iface_stats.</p>

<pre>typedef enum{
        SG_IFACE_DUPLEX_FULL,
        SG_IFACE_DUPLEX_HALF,
        SG_IFACE_DUPLEX_UNKNOWN
}sg_iface_duplex;
    </pre>
<p>Note: The SG_IFACE_DUPLEX_UNKNOWN value could mean that duplex hasn't been negotiated yet.</p>

<pre>typedef struct {
        char *interface_name;
        int speed;
        sg_iface_duplex duplex;
        int up;
        time_t systime;
} sg_network_iface_stats;
    </pre>
<dl> 
<dt>interface_name</dt> 
<dd>The name known to the operating system. (eg. on linux it might be eth0)</dd> 
<dt>speed</dt> 
<dd>The speed of the interface, in megabits/sec.</dd> 
<dt>duplex</dt> 
<dd>The duplex state the interface is in. See sg_iface_duplex for permitted values.</dd> 
<dt>up</dt> 
<dd>Whether the interface is up.</dd> 
<dt>systime</dt> 
<dd>The timestamp when the above stats where collected in seconds since epoch</dd>
</dl> <h2>BUGS</h2>
<p>Getting specific details may require elevated privileges, eg. on Linux the interface speed isn't visible to non-privileged processes.</p>
<p>The compare functions exist rather for backward compatibility than for functionality enhancements. Limited flexibility (e.g. reverse order) and lack of optimising opportunities for the compiler leads to the recommendation to implement the required compare routines locally.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
