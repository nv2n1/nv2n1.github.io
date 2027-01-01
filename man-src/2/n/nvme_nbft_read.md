---
title: "nvme_nbft_read(2)"
name: "nvme_nbft_read"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nbft_read/"
description: "nvme_nbft_read – Read and parse contents of an ACPI NBFT table"
---

<p>nvme_nbft_read – Read and parse contents of an ACPI NBFT table</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_nbft_read (struct nbft_info **nbft , const char *filename );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>nbft</dt> 
<dd>Parsed NBFT table data.</dd> 
<dt>filename</dt> 
<dd>Filename of the raw NBFT table to read.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Read and parse the specified NBFT file into a struct nbft_info. Free with <b>nvme_nbft_free</b>.</p> <h2>RETURN</h2>
<p>0 on success, errno otherwise.</p>
