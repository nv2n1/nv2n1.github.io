---

title: "gdal-config(1)"
name: "gdal-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-config/"
description: "gdal-config – Determines various information about a GDAL installation."
---

<p>gdal-config – Determines various information about a GDAL installation.</p>
<p>Determines various information about a GDAL installation.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal-config [OPTIONS]
Options:
        [--prefix[=DIR]]
        [--libs]
        [--cflags]
        [--version]
        [--ogr-enabled]
        [--formats]</code></pre><h2>DESCRIPTION</h2>
<p>This utility script (available on Unix systems) can be used to determine various information about a GDAL installation. It is normally just used by configure scripts for applications using GDAL but can be queried by an end user.</p> <dl> 
<dt><b>--prefix</b></dt> 
<dd>the top level directory for the GDAL installation.</dd>
</dl><dl> 
<dt><b>--libs</b></dt> 
<dd>The libraries and link directives required to use GDAL.</dd>
</dl><dl> 
<dt><b>--cflags</b></dt> 
<dd>The include and macro definition required to compiled modules using GDAL.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Reports the GDAL version.</dd>
</dl><dl> 
<dt><b>--ogr-enabled</b></dt> 
<dd>Reports &quot;yes&quot; or &quot;no&quot; to standard output depending on whether OGR is built into GDAL.</dd>
</dl><dl> 
<dt><b>--formats</b></dt> 
<dd>Reports which formats are configured into GDAL to stdout.</dd>
</dl><h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
