---
title: "mtp_LIBMTP_filesampledata_struct(3)"
name: "mtp_libmtp_filesampledata_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_filesampledata_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t width uint32_t height uint32_t duration LIBMTP_filetype_t filetype uint64_t size char * data</p><h2>Detailed Description</h2>
<p>LIBMTP Object RepresentativeSampleData Structure</p> <h2>Field Documentation</h2> <h3>char* LIBMTP_filesampledata_struct::data</h3>
<p>Sample data</p>
<p>Referenced by <b>LIBMTP_destroy_filesampledata_t()</b>, <b>LIBMTP_Get_Representative_Sample()</b>, and <b>LIBMTP_Send_Representative_Sample()</b>.</p> <h3>uint32_t LIBMTP_filesampledata_struct::duration</h3>
<p>Duration in milliseconds if it is audio</p>
<p>Referenced by <b>LIBMTP_Get_Representative_Sample()</b>, <b>LIBMTP_Get_Representative_Sample_Format()</b>, and <b>LIBMTP_Send_Representative_Sample()</b>.</p> <h3><b>LIBMTP_filetype_t</b> LIBMTP_filesampledata_struct::filetype</h3>
<p>Filetype used for the sample</p>
<p>Referenced by <b>LIBMTP_Get_Representative_Sample()</b>, <b>LIBMTP_Get_Representative_Sample_Format()</b>, and <b>LIBMTP_Send_Representative_Sample()</b>.</p> <h3>uint32_t LIBMTP_filesampledata_struct::height</h3>
<p>Height of sample if it is an image</p>
<p>Referenced by <b>LIBMTP_Get_Representative_Sample()</b>, <b>LIBMTP_Get_Representative_Sample_Format()</b>, and <b>LIBMTP_Send_Representative_Sample()</b>.</p> <h3>uint64_t LIBMTP_filesampledata_struct::size</h3>
<p>Size of sample data in bytes</p>
<p>Referenced by <b>LIBMTP_Get_Representative_Sample()</b>, <b>LIBMTP_Get_Representative_Sample_Format()</b>, and <b>LIBMTP_Send_Representative_Sample()</b>.</p> <h3>uint32_t LIBMTP_filesampledata_struct::width</h3>
<p>Width of sample if it is an image</p>
<p>Referenced by <b>LIBMTP_Get_Representative_Sample()</b>, <b>LIBMTP_Get_Representative_Sample_Format()</b>, and <b>LIBMTP_Send_Representative_Sample()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
