---
title: "llapi_file_get_stripe(3)"
name: "llapi_file_get_stripe"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_file_get_stripe/"
description: "llapi_file_get_stripe – get striping information for a file or a directory on a Lustre filesystem"
---

<p>llapi_file_get_stripe – get striping information for a file or a directory on a Lustre filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int llapi_file_get_stripe(const char *path, void *lum);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_file_get_stripe()</b> returns striping information for a file or a directory <i>path</i> in <i>lum</i> (which should point to a large enough memory region) in one of the following formats:</p>

<pre>struct lov_user_md_v1 {
        __u32 lmm_magic;
        __u32 lmm_pattern;
        __u64 lmm_object_id;
        __u64 lmm_object_seq;
        __u32 lmm_stripe_size;
        __u16 lmm_stripe_count;
        __u16 lmm_stripe_offset;
        struct lov_user_ost_data_v1 lmm_objects[];
} __attribute__((packed));
struct lov_user_md_v3 {
        __u32 lmm_magic;
        __u32 lmm_pattern;
        __u64 lmm_object_id;
        __u64 lmm_object_seq;
        __u32 lmm_stripe_size;
        __u16 lmm_stripe_count;
        __u16 lmm_stripe_offset;
        char  lmm_pool_name[LOV_MAXPOOLNAME + 1];
        struct lov_user_ost_data_v1 lmm_objects[];
} __attribute__((packed));</pre>
<dl> 
<dt><i>lmm_magic</i></dt> 
<dd>specifies the format of the returned striping information. <b>LOV_MAGIC_V1</b> is used for lov_user_md_v1. <b>LOV_MAGIC_V3</b> is used for lov_user_md_v3.</dd> 
<dt><i>lmm_pattern</i></dt> 
<dd>holds the striping pattern. Only <b>LOV_PATTERN_RAID0</b> is possible in this Lustre version.</dd> 
<dt><i>lmm_object_id</i></dt> 
<dd>holds the MDS object id.</dd> 
<dt><i>lmm_object_gr</i></dt> 
<dd>holds the MDS object group.</dd> 
<dt><i>lmm_stripe_size</i></dt> 
<dd>holds the stripe size in bytes.</dd> 
<dt><i>lmm_stripe_count</i></dt> 
<dd>holds the number of OSTs the file is striped across.</dd> 
<dt><i>lmm_stripe_offset</i></dt> 
<dd>holds the OST index from which the file starts.</dd> 
<dt><i>lmm_pool_name</i></dt> 
<dd>holds the OST pool name to which the file belongs.</dd> 
<dt><i>lmm_objects</i></dt> 
<dd>is an array of <i>lmm_stripe_count</i> members containing per OST file information in the following format:</dd>
</dl>

<pre>struct lov_user_ost_data_v1 {
        __u64 l_object_id;
        __u64 l_object_seq;
        __u32 l_ost_gen;
        __u32 l_ost_idx;
} __attribute__((packed));</pre>
<dl> 
<dt><i>l_object_id</i></dt> 
<dd>holds the OST object id.</dd> 
<dt><i>l_object_seq</i></dt> 
<dd>holds the OST object group.</dd> 
<dt><i>l_ost_gen</i></dt> 
<dd>holds the generation of the OST index.</dd> 
<dt><i>l_ost_idx</i></dt> 
<dd>holds the OST index in LOV.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_file_get_stripe()</b> returns:</p>
<dl> 
<dt>0</dt> 
<dd>on success</dd> 
<dt>!= 0</dt> 
<dd>on failure, <i>errno</i> is set appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><small>ENOMEM</small></dt> 
<dd>failed to allocate memory.</dd> 
<dt><small>ENAMETOOLONG</small></dt> 
<dd><i>path</i> was too long.</dd> 
<dt><small>ENOENT</small></dt> 
<dd><i>path</i> does not point to a file or a directory.</dd> 
<dt><small>ENOTTY</small></dt> 
<dd><i>path</i> does not point to a Lustre filesystem.</dd> 
<dt><small>EFAULT</small></dt> 
<dd>memory region pointed by <i>lum</i> is not properly mapped.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;sys/vfs.h&gt;
#include &lt;lustre/lustreapi.h&gt;
static inline int maxint(int a, int b)
{
        return a &gt; b ? a : b;
}
static void *alloc_lum()
{
        int v1, v3, join;
        v1 = sizeof(struct lov_user_md_v1) +
             LOV_MAX_STRIPE_COUNT * sizeof(struct lov_user_ost_data_v1);
        v3 = sizeof(struct lov_user_md_v3) +
             LOV_MAX_STRIPE_COUNT * sizeof(struct lov_user_ost_data_v1);
        return malloc(maxint(v1, v3));
}
int main(int argc, char** argv)
{
        struct lov_user_md *lum_file = NULL;
        int rc;
        int lum_size;
        if (argc != 2) {
                fprintf(stderr, &quot;Usage: %s &lt;filename&gt;\n&quot;, argv[0]);
                return 1;
        }
        lum_file = alloc_lum();
        if (lum_file == NULL) {
                rc = ENOMEM;
                goto cleanup;
        }
        rc = llapi_file_get_stripe(argv[1], lum_file);
        if (rc) {
                rc = errno;
                goto cleanup;
        }
        /* stripe_size stripe_count */
        printf(&quot;%d %d\n&quot;,
               lum_file-&gt;lmm_stripe_size,
               lum_file-&gt;lmm_stripe_count);
cleanup:
        if (lum_file != NULL)
                free(lum_file);
        return rc;
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_file_get_stripe()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lustreapi</b>(7)</p>
