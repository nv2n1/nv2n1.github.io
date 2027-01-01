---
title: "llapi_get_fsname_instance(3)"
name: "llapi_get_fsname_instance"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_get_fsname_instance/"
description: "llapi_get_fsname_instance, llapi_get_fsname, llapi_get_instance, llapi_getname – get the client filesystem name and instance"
---

<p>llapi_get_fsname_instance, llapi_get_fsname, llapi_get_instance, llapi_getname – get the client filesystem name and instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int llapi_getname(const char *path, char *name, size_t namelen);
int llapi_get_fsname_instance(const char *path, char *fsname,
                              size_t fsname_len, char *instance,
                              size_t instance_len);
int llapi_get_fsname(const char *path, char *fsname,
                     size_t fsname_len);
int llapi_get_instance(const char *path, char *instance,
                       size_t instance_len);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_get_fsname_instance()</b> retrieves the filesystem fsname and instance for the specified <i>path</i> and stores them in the <i>fsname</i> and <i>instance</i> buffers respectively, each of which can respectively hold at least <i>fsname_len</i> (at least <b>LUSTRE_MAXFSNAME</b> bytes), and <i>instance_len</i> (at least <b>LUSTRE_MAXINSTANCE</b> bytes). If only the fsname or instance identifier is needed, then the respective <b>llapi_get_fsname</b>(3) or <b>llapi_get_instance</b>(3) function can be used. The <b>llapi_getname</b>(3) function returns the combined <i>fsname</i>-<i>instance</i> string.</p>
<p>The filesystem <i>fsname</i> is a short name like '<b>testfs</b>' or '<b>lfs2g</b>' used to identify the filesystem on the clients and servers for mounting and configuration. The <i>instance</i> is a client-unique temporary identifier like '<b>ffff8803c9c0f000</b>' that differentiates multiple mounts of the same filesystem on the same client. The instance is not guaranteed to be unique between different clients, nor is it expected to be the same for repeated mounts on the same client.</p>
<p>The filesystem identifier is used in client-side parameters, like <b>mdc.</b><i>fsname</i><b>-MDT0000-mdc-</b><i>instance</i><b>.max_rpcs_in_flight</b> for MDC and OSC devices, or <b>llite.</b><i>fsname</i><b>-</b><i>instance</i><b>.max_cached_mb</b> and similar for llite tunable values and statistics.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>on success, or</dd> 
<dt>-ve</dt> 
<dd>error code on failure and sets errno appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid filesystem information found.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The <i>fsname_len</i>, <i>instance_len</i>, or <i>namelen</i> buffer length was not large enough to hold the string.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_get_fsname_instance()</b>, <b>llapi_get_fsname()</b>, <b>llapi_get_instance()</b>, and <b>llapi_getname()</b> are part of the <b>lustre</b>(7) user application interface library. <b>llapi_get_fsname_instance</b> and <b>llapi_get_fsname</b> were added in release 2.14.0. <b>llapi_get_instance</b> and <b>llapi_getname</b> were added in release 2.2.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs-getname</b>(1), <b>lustreapi</b>(7)</p>
