---
title: "llapi_search_ost(3)"
name: "llapi_search_ost"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_search_ost/"
description: "llapi_search_tgt, llapi_search_mdt, llapi_search_ost – verify OST or MDT is in specified pool"
---

<p>llapi_search_tgt, llapi_search_mdt, llapi_search_ost – verify OST or MDT is in specified pool</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_search_tgt(const char *fsname, const char *pool_name,
                     const char *tgt_name, bool is_mdt);
int llapi_search_mdt(const char *fsname, const char *pool_name,
                     const char *tgt_name);
int llapi_search_ost(const char *fsname, const char *pool_name,
                     const char *tgt_name);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_search_tgt()</b> verifies that the specified <i>tgt_name</i> is a valid MDT or OST (depending on whether <i>is_mdt</i> is <b>true</b> or <b>false</b>, respectively) in the filesystem named <i>fsname</i> and (if specified) in the pool named <i>pool_name</i> of that filesystem. At least <i>fsname</i> must be non-NULL, but <i>pool_name</i> may be <b>NULL</b> if just checking for the existence of the target, and <i>tgt_name</i> may be <b>NULL</b>, if only checking the existence of <i>pool_name</i>.</p>
<p>The <b>llapi_search_mdt()</b> and <b>llapi_search_ost()</b> functions are simple convenience/compatibility wrappers of <b>llapi_search_tgt()</b> that set <i>is_mdt</i> appropriately for the target type.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_search_tgt()</b> returns 1 if <i>tgt_name</i> (or <i>pool_name</i> if <i>tgt_name</i> is <b>NULL</b>) is found in the specified pool (or <i>filesystem</i> if <i>pool_name</i> is <b>NULL</b>). It returns 0 if <i>tgt_name</i> (<i>pool_name</i>) if it is not found in the specified pool (<i>filesystem</i>). A negative errno is returned if an error occurred, in which case errno is also set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>fsname</i> is NULL or zero-length, or both <i>pool_name</i> and <i>tgt_name</i> are <b>NULL</b>.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>pool_name</i> is specified but is not part of <i>fsname</i>.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_search_tgt()</b>, <b>llapi_search_mdt()</b> and <b>llapi_search_ost()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_pool_name_verify</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
