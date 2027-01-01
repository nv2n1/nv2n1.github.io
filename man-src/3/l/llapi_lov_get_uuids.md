---
title: "llapi_lov_get_uuids(3)"
name: "llapi_lov_get_uuids"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_lov_get_uuids/"
description: "llapi_lmv_get_uuids, llapi_lov_get_uuids – Get device uuids"
---

<p>llapi_lmv_get_uuids, llapi_lov_get_uuids – Get device uuids</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_lmv_get_uuids(int fd, struct obd_uuid *uuidp, int *mdt_count);"
int llapi_lov_get_uuids(int fd, struct obd_uuid *uuidp, int *ost_count);"</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>llapi_lmv_get_uuids()</b> and <b>llapi_lov_get_uuids()</b>, gets the uuids for respective device type.</p>
<p><i>fd</i> is the file decriptor for mount point, <i>uuidp</i> is preallocated array of obd_uuid to hold uuids</p>
<p><i>ost_count</i> returns the count of uuids in the <i>uuidp</i> array.</p> <h2>RETURN VALUES</h2>
<p>Return the device uuids on success or a negative errno value on failure.</p> <h2>AVAILABILITY</h2>
<p><b>llapi_lmv_get_uuids()</b>, <b>llapi_lov_get_uuids()</b> are part of the <b>lustre</b>(7) user application interface library since before release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_file_fget_lov_uuid</b>(3), <b>llapi_file_get_lmv_uuid</b>(3), <b>llapi_file_get_lov_uuid</b>(3), <b>llapi_get_obd_count</b>(3), <b>llapi_search_ost</b>(3), <b>lustreapi</b>(7)</p>
