---
title: "nhlt-dmic-info(1)"
name: "nhlt-dmic-info"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nhlt-dmic-info/"
description: "nhlt-dmic-info – dump microphone array information from ACPI NHLT table"
---

<p>nhlt-dmic-info – dump microphone array information from ACPI NHLT table</p> <h2>SYNOPSIS</h2>
<pre><code>nhlt-dmic-info [-option]</code></pre><h2>DESCRIPTION</h2>
<p><b></b><b>nhlt-dmic-info</b><b></b><b> dumps microphone array information from ACPI NHLT</b> <b>table in JSON format.</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h</i> | <i>--help</i></dt> 
<dd> <p>Prints the help information.</p>  </dd> 
<dt><i>-f &lt;file&gt;</i> | <i>--file=&lt;file&gt;</i></dt> 
<dd> <p>Input file with the binary ACPI NHLT table (default is <b>/sys/firmware/acpi/tables/NHLT</b>).</p>  </dd> 
<dt><i>-o &lt;file&gt;</i> | <i>--output=&lt;file&gt;</i></dt> 
<dd> <p>JSON output file (default is stdout: <b>-</b>).</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>nhlt-dmic-info -f nhlt.bin -o dmic.json</b>
</pre> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p><b>nhlt-dmic-info</b> is by Jaroslav Kysela &lt;perex@perex.cz&gt;. This document is by Jaroslav Kysela &lt;perex@perex.cz&gt;.</p>
