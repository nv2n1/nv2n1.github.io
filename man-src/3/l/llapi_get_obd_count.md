---
title: "llapi_get_obd_count(3)"
name: "llapi_get_obd_count"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_get_obd_count/"
description: "llapi_get_obd_count – get number of MDT/OST targets for Lustre mountpoint"
---

<p>llapi_get_obd_count – get number of MDT/OST targets for Lustre mountpoint</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_get_obd_count(char *mnt, int *count, int is_mdt);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_get_obd_count()</b> returns the number of Object Storage Targets (OSTs) or Metadata Targets (MDTs), configured for the Lustre filesystem mounted at <b>mnt</b>.</p>
<p><i>mnt</i> is the path to the Lustre mount point or a directory within it.</p>
<p><i>count</i> is a pointer to an integer where the resulting target count will be stored.</p>
<p><i>is_mdt</i> is a boolean. If non-zero, it returns the MDT count; if zero, it returns the OST count.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_get_obd_count()</b> returns 0 on success. On failure, it returns a negative errno value.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOENT</b></dt> 
<dd>The path specified by <i>mnt</i> does not exist.</dd> 
<dt><b>-ENOTDIR</b></dt> 
<dd>The path specified by <i>mnt</i> is not a directory.</dd> 
<dt><b>-ENOTTY</b></dt> 
<dd>The path specified by <i>mnt</i> is not on a Lustre filesystem.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_get_obd_count()</b> is part of the <b>lustre</b>(7) user application interface library since release 1.8.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_lmv_get_uuids</b>(3), <b>llapi_lov_get_uuids</b>(3), <b>lustreapi</b>(7)</p>
