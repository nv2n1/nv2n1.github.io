---
title: "sg_get_disk_io_stats_diff_between(3)"
name: "sg_get_disk_io_stats_diff_between"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_disk_io_stats_diff_between/"
description: "sg_get_disk_io_stats, sg_get_disk_io_stats_r, sg_get_disk_io_stats_diff, sg_get_disk_io_stats_diff_between, sg_free_disk_io_stats, sg_disk_io_compare_name, sg_disk_io_compare_traffic – get disk io statistics"
---

<p>sg_get_disk_io_stats, sg_get_disk_io_stats_r, sg_get_disk_io_stats_diff, sg_get_disk_io_stats_diff_between, sg_free_disk_io_stats, sg_disk_io_compare_name, sg_disk_io_compare_traffic – get disk io statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_disk_io_stats *sg_get_disk_io_stats
(size_t *entries);
sg_disk_io_stats *sg_get_disk_io_stats_r
(size_t *entries);
sg_disk_io_stats *sg_get_disk_io_stats_diff
(size_t *entries);
sg_disk_io_stats *sg_get_disk_io_stats_diff_between
(const sg_disk_io_stats *cur, const sg_disk_io_stats *last, size_t *entries);
sg_error sg_free_disk_io_stats
(sg_disk_io_stats *data);
int sg_disk_io_compare_name
(const void *va, const void *vb);
int sg_disk_io_compare_traffic
(const void *va, const void *vb);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sg_get_disk_io_stats</b> functions provide disk I/O statistics on a per disk basis. All get- and diff-functions take an optional entries parameter, which points (when given) to a size_t to take the number of returned vector entries.</p>
<p>The <b>sg_get_disk_io_stats</b>() and <b>sg_get_disk_io_stats_r</b>() functions deliver the I/O-statistics since the disk has been attached to the system. The <b>sg_get_disk_io_stats_diff</b>() and <b>sg_get_disk_io_stats_diff_between</b>() deliver the difference between two calls of <b>sg_get_disk_io_stats</b>() or <b>sg_get_disk_io_stats_r</b>(), respectively.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_disk_io_stats</td> <td style="border-right-style: solid;">sg_disk_io_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_disk_io_stats_r</td> <td style="border-right-style: solid;">sg_disk_io_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_disk_io_stats_diff</td> <td style="border-right-style: solid;">sg_disk_io_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_disk_io_stats_diff_between</td> <td style="border-right-style: solid;">sg_disk_io_stats *</td> <td>caller</td> </tr>
</table>
<p>sg_disk_io_stats vectors got from <b>sg_get_disk_io_stats_r</b>() or <b>sg_get_disk_io_stats_diff_between</b>() must be freed using <b>sg_free_disk_io_stats</b>() when not needed any more. The caller is responsible for doing it.</p>
<p>Additionally two support functions for <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3) are available: <b>sg_disk_io_compare_name</b>() and <b>sg_disk_io_compare_traffic</b>().</p>
<p><b>Example</b></p>

<pre>size_t entries;
sg_disk_io_stats *io_stats = NULL;
while( NULL != ( io_stats = sg_get_disk_io_stats_diff(&amp;entries) ) ) {
    /* show disks with most traffic first */
    qsort( io_stats, entries, sizeof(io_stats[0]), &amp;sg_disk_io_compare_traffic );
    show_disk_io_stats( io_stats );
}
        </pre>
<p>On some platforms, such as Solaris 7, the kernel value is stored in a 32bit int, so wraps around when it reaches 4GB. Other platforms, such as Solaris 8 (and most other modern systems), hold the value in a 64bit int, which wraps somewhere near 17 million terabytes. The <b>sg_get_disk_io_stats_diff</b>() function and the <b>sg_get_disk_io_stats_diff_between</b>() function care about these overflows and try to detect overflows when the diff is calculated.</p>
<p>On Solaris libstatgrab will attempt to get the cXtXdXsX representation for the disk_name string. If it fails it will use a name like sd0. On some systems programs calling libstatgrab will need elevated privileges to lookup some of the names. The mappings are built up when <b>sg_init</b>() is called for the first time.</p> <h2>RETURN VALUES</h2>
<p>All diskio statistics return a pointer to a structure of type sg_disk_io_stats.</p>

<pre>typedef struct {
        char *disk_name;
        unsigned long long read_bytes;
        unsigned long long write_bytes;
        time_t systime;
} sg_disk_io_stats;
    </pre>
<dl> 
<dt>disk_name</dt> 
<dd>The name known to the operating system. (eg. on linux it might be hda)</dd> 
<dt>read_bytes</dt> 
<dd>The number of bytes the disk has read.</dd> 
<dt>write_bytes</dt> 
<dd>The number of bytes the disk has written.</dd> 
<dt>systime</dt> 
<dd>The time period over which read_bytes and write_bytes were transferred.</dd>
</dl> <h2>BUGS</h2>
<p><b>sg_get_disk_io_stats_diff</b> and <b>sg_get_disk_io_stats_diff_between</b> compare two lists of disk (block device) related I/O statistics. Each entry occurring only in the second list is passed through to the resulting list as if it would have been compared to an entry with all statistic values set to 0. This implies, on the very first call <b>sg_get_disk_io_stats_diff</b> will return the same as <b>sg_get_disk_io_stats</b>.</p>
<p>On operating systems that hold only 32bits of data there is a problem if the values wrap twice. For example, on Solaris 7 if 9GB is transferred and the operating system wraps at 4GB, the <b>sg_get_disk_io_stats_diff</b>() function will return 5GB.</p>
<p>The compare functions exists rather for backward compatibility than for functionality enhancements. Limited flexibility (e.g. reverse order) and lack of optimising opportunities for the compiler leads to the recommendation to implement the required compare routines locally.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
