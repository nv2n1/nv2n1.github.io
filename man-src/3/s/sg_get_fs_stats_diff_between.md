---
title: "sg_get_fs_stats_diff_between(3)"
name: "sg_get_fs_stats_diff_between"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_fs_stats_diff_between/"
description: "sg_get_fs_stats_diff_between – get file system statistics"
---

<p>sg_get_fs_stats, sg_get_fs_stats_r, sg_get_fs_stats_diff, sg_get_fs_stats_diff_between, sg_free_fs_stats, sg_get_valid_filesystems, sg_set_valid_filesystems, sg_fs_compare_device_name, sg_fs_compare_mnt_point - get file system statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_fs_stats *sg_get_fs_stats
(size_t *entries);
sg_fs_stats *sg_get_fs_stats_r
(size_t *entries);
sg_fs_stats *sg_get_fs_stats_diff
(size_t *entries);
sg_fs_stats *sg_get_fs_stats_diff_between
(const sg_fs_stats *cur, const sg_fs_stats *last, size_t *entries);
sg_error sg_free_fs_stats
(sg_fs_stats *data);
const char **sg_get_valid_filesystems
(size_t *entries);
sg_error sg_set_valid_filesystems
(const char *valid_fs[]);
int sg_fs_compare_device_name
(const void *va, const void *vb);
int sg_fs_compare_mnt_point
(const void *va, const void *vb);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sg_get_fs_stats</b> functions provide statistics of mounted file systems. Both functions take an optional entries parameter, which points (when given) to a size_t to take the number of returned vector entries.</p>
<p>The <b>sg_get_fs_stats</b>() and <b>sg_get_fs_stats_r</b>() functions deliver the file system statistics of the moment the function is called. The <b>sg_get_fs_stats_diff</b>() and <b>sg_get_fs_stats_diff_between</b>() deliver the difference between two calls of <b>sg_get_fs_stats</b>() or <b>sg_get_fs_stats_r</b>(), respectively.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_fs_stats</td> <td style="border-right-style: solid;">sg_fs_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_fs_stats_r</td> <td style="border-right-style: solid;">sg_fs_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_fs_stats_diff</td> <td style="border-right-style: solid;">sg_fs_stats *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_fs_stats_diff_between</td> <td style="border-right-style: solid;">sg_fs_stats *</td> <td>caller</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_valid_filesystems</td> <td style="border-right-style: solid;">char **</td> <td>libstatgrab (global)</td> </tr>
</table>
<p>The sg_fs_stats vectors received from <b>sg_get_fs_stats_r</b>() or <b>sg_get_fs_stats_diff_between</b>() must be freed using <b>sg_free_fs_stats</b>() when not needed anymore. The caller is responsible for doing it.</p>
<p>The statgrab library comes with a built-in list of valid file system types depending on the operating system it was compiled for. Some operating systems additionally provide an API to learn the file system types known or valid to the running OS instance, which is used when detected. Nevertheless there are known problems when collecting file system statistics: network file systems are mounted from delaunched servers, file system developers run an experimental driver etc.</p>
<p>To prevent processes hang in getting file system statistics or allow developers to test their drivers, the processes may modify the list of valid file systems using the <b>sg_get_valid_filesystems</b>() and the <b>sg_set_valid_filesystems</b>(). The list of char * parameters both functions work with is always finished with an element pointing to NULL.</p>
<p>The returned list of <b>sg_get_valid_filesystems</b>() must not be modified. Always copy the list into an own structure, if you plan to extend or reduce the list:</p>
<p><b>Remove Network FS Example</b></p>

<pre>int compare_fs_type(const void *va, const void *vb) {
    const char **a = (const char **)va;
    const char **b = (const char **)vb;
    return strcmp( *a, *b );
}
void filter_network_fs_types(void) {
    /* known network file system names on different platforms */
    const char *nfs_types[] = { &quot;nfs&quot;, &quot;nfs3&quot;, &quot;nfs4&quot;, &quot;cifs&quot;, &quot;smbfs&quot;, &quot;samba&quot; };
    const size_t nfs_types_count = sizeof(nfs_types) / sizeof(nfs_types[0])
    size_t fs_entries = 0;
    const char **orig_valid_fs = sg_get_valid_filesystems(&amp;fs_entries);
    /* duplicate into own memory to modify list */
    char **valid_fs = calloc( entries + 1, sizeof(valid_fs[0]) );
    memcpy( valid_fs, orig_valid_fs, (entries + 1) * sizeof(valid_fs[0]) );
    size_t i;
    for( i = 0; i &lt; nfs_types_count; ++i ) {
        char **inv_fs = bsearch( &amp;nfs_types[i], &amp;valid_fs[0],
                                 fs_entries, sizeof(valid_fs[0]),
                                 compare_fs_type );
        if( NULL != inv_fs ) {
            /* copy including trailing NULL pointer */
            memmove( inv_fs, inv_fs + 1, fs_entries - (inv_fs - valid_fs) );
            --fs_entries;
        }
    }
    sg_set_valid_filesystems( valid_fs );
    free( valid_fs );
}
        </pre>
<p>Note that there's no need to duplicate the strings contained in the list of valid file systems in the above example - they aren't modified.</p>
<p>The list returned by <b>sg_get_valid_filesystems</b>() might become invalid when used while the process makes calls to <b>sg_set_valid_filesystems</b>(). None of the sg_fs_stats functions protect the access to the globally used storage where the own copy of the list of the valid file systems is held. It's the responsibility of the caller not to mix configuration calls with calls to fetch statistics.</p>
<p>Additionally two support functions for <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3) are available: <b>sg_fs_compare_device_name</b>() and <b>sg_fs_compare_mnt_point</b>().</p>
<p><b>Sort Example</b></p>

<pre>size_t entries;
sg_fs_stats *fs_stats = NULL;
while( NULL != ( fs_stats = sg_get_fs_stats_diff(&amp;entries) ) ) {
    /* order entries alphabetically using the mountpoint */
    qsort( fs_stats, entries, sizeof(fs_stats[0]), &amp;sg_fs_compare_mnt_point );
    show_fs_stats( fs_stats );
}
        </pre> <h2>RETURN VALUES</h2>
<p><b>sg_get_fs_stats</b> returns a pointer to a structure of type sg_fs_stats.</p>

<pre>typedef enum {
        sg_fs_unknown  = 0,
        sg_fs_regular  = 1 &lt;&lt; 0,
        sg_fs_special  = 1 &lt;&lt; 1,
        sg_fs_loopback = 1 &lt;&lt; 2,
        sg_fs_remote   = 1 &lt;&lt; 3,
        sg_fs_local    = (sg_fs_regular | sg_fs_special),
        sg_fs_alltypes = (sg_fs_regular | sg_fs_special | sg_fs_loopback | sg_fs_remote)
} sg_fs_device_type;
    </pre>

<pre>typedef struct {
        char *device_name;
        char *fs_type;
        char *mnt_point;
        sg_fs_device_type device_type;
        unsigned long long size;
        unsigned long long used;
        unsigned long long free;
        unsigned long long avail;
        unsigned long long total_inodes;
        unsigned long long used_inodes;
        unsigned long long free_inodes;
        unsigned long long avail_inodes;
        unsigned long long io_size;
        unsigned long long block_size;
        unsigned long long total_blocks;
        unsigned long long free_blocks;
        unsigned long long used_blocks;
        unsigned long long avail_blocks;
        time_t systime;
} sg_fs_stats;
    </pre>
<dl> 
<dt>device_name</dt> 
<dd>The name known to the operating system. (eg. on linux it might be hda)</dd> 
<dt>fs_type</dt> 
<dd>The file system type of the file system (eg. hpfs or ufs).</dd> 
<dt>mnt_point</dt> 
<dd>The mount point at which the file system is mounted.</dd> 
<dt>device_type</dt> 
<dd>The device type of the file system, currently not filled and always sg_fs_unknown.</dd> 
<dt>size</dt> 
<dd>The total size, in bytes, of the file system. <p>size = used + free</p> </dd> 
<dt>used</dt> 
<dd>The amount of space, in bytes, used on the file system.</dd> 
<dt>avail</dt> 
<dd>The amount of space, in bytes, available on the file system for non-privileged users/processes (free space less reserved space). <p>avail = free - reserved</p> </dd> 
<dt>free</dt> 
<dd>The amount of space, in bytes, free on the file system.</dd> 
<dt>total_inodes</dt> 
<dd>The total number of inodes in the file system.</dd> 
<dt>used_inodes</dt> 
<dd>The number of used inodes in the file system.</dd> 
<dt>free_inodes</dt> 
<dd>The number of free inodes in the file system.</dd> 
<dt>avail_inodes</dt> 
<dd>The number of free inodes available to non-privileged processes.</dd> 
<dt>io_size</dt> 
<dd>A suggested optimal block size for I/O operations -- if you're reading or writing lots of data, do it in chunks of this size.</dd> 
<dt>block_size</dt> 
<dd>The size in bytes of the minimum unit of allocation on this file system.</dd> 
<dt>total_blocks</dt> 
<dd>The total number of blocks in the file system.</dd> 
<dt>free_blocks</dt> 
<dd>The number of free blocks in the file system.</dd> 
<dt>used_blocks</dt> 
<dd>The number of used blocks in the file system.</dd> 
<dt>avail_blocks</dt> 
<dd>The number of free blocks available to non-privileged processes.</dd> 
<dt>systime</dt> 
<dd>The time in seconds since epoch when the statistic was retrieved from kernel.</dd>
</dl> <h2>BUGS</h2>
<p>Only mounted file systems are recognised.</p>
<p>Some file systems might be reported twice when mounted on different mount points.</p>
<p>The compare functions exist rather for backward compatibility than for functionality enhancements. Limited flexibility (e.g. reverse order) and lack of optimising opportunities for the compiler leads to the recommendation to implement the required compare routines locally.</p>
<p>Calling <b>sg_set_valid_filesystems</b> with an empty list with clear the internal list of valid file systems. There's currently no way to reset to the initial list.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
