---
title: "llapi_layout_pool_name_set(3)"
name: "llapi_layout_pool_name_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_pool_name_set/"
description: "llapi_layout_pool_name_get, llapi_layout_pool_name_set – get or set the OST pool name of a Lustre file"
---

<p>llapi_layout_pool_name_get, llapi_layout_pool_name_set – get or set the OST pool name of a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_pool_name_get(const struct llapi_layout *layout,
                               char *pool_name, size_t n);
int llapi_layout_pool_name_set(struct llapi_layout *layout,
                               const char *pool_name);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_layout_pool_name_get()</b> stores into <i>pool_name</i> up to <i>n</i> characters of the name of the pool of OSTs associated with <i>layout</i>.</p>
<p><b>llapi_layout_pool_name_set()</b> sets the OST pool name of <i>layout</i> to <i>pool_name</i>, up to <b>LOV_MAXPOOLNAME</b> characters. If <i>pool_name</i> uses &quot;fsname.pool&quot; notation to qualify the pool name with a filesystem name, the &quot;fsname.&quot; portion will be silently discarded before storing the value.</p>
<p><b>llapi_layout_pool_name_set()</b> will validate that the <i>pool_name</i> is not longer than the maximum allowed name and only contains valid characters (per <i>llapi_pool_name_validate (3)),</i> but does not validate that <i>pool_name</i> names an existing non-empty pool, since it is not known a priori which filesystem <i>layout</i> will be applied to. However, the function <b>llapi_layout_file_create()</b> will fail if given a <i>layout</i> with a pool that does not exist or contains no OSTs.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_pool_name_get()</b> and <b>llapi_layout_pool_name_set()</b> return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<p>Errors from <i>llapi_pool_name_validate</i>(3) will be returned on malformed pool names.</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>NOTES</h2>
<p>A pool defines a set of OSTs from which objects may be allocated to store a file in a Lustre filesystem. Pools are created by the filesystem administrator using the <b>lctl</b>(1) command. This API allows an application to create a file within an existing pool, or to query the name of a pool that a file was created in. It does not provide an interface for creating or destroying pools. Refer to the Lustre Operations Manual for detailed background material about OST pools.</p> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_pool_name_get()</b> and <b>llapi_layout_pool_name_set()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(1), <b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_pool_name_validate</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
