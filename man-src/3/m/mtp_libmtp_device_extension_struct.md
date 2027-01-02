---
title: "mtp_LIBMTP_device_extension_struct(3)"
name: "mtp_libmtp_device_extension_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_device_extension_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>char * name int major int minor LIBMTP_device_extension_t * next</p><h2>Detailed Description</h2>
<p>MTP device extension holder struct</p> <h2>Field Documentation</h2> <h3>int LIBMTP_device_extension_struct::major</h3>
<p>Major revision of extension</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>.</p> <h3>int LIBMTP_device_extension_struct::minor</h3>
<p>Minor revision of extension</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>.</p> <h3>char* LIBMTP_device_extension_struct::name</h3>
<p>Name of extension e.g. &quot;foo.com&quot;</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, <b>LIBMTP_Open_Raw_Device_Uncached()</b>, and <b>LIBMTP_Release_Device()</b>.</p> <h3>LIBMTP_device_extension_t* LIBMTP_device_extension_struct::next</h3>
<p>Pointer to the next extension or NULL if this is the last extension.</p>
<p>Referenced by <b>LIBMTP_Dump_Device_Info()</b>, <b>LIBMTP_Open_Raw_Device_Uncached()</b>, and <b>LIBMTP_Release_Device()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
