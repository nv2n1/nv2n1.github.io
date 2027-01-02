---
title: "ao-telem(1)"
name: "ao-telem"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-telem/"
description: "ao-telem – Analyze a telemetry log"
---

<p>ao-telem – Analyze a telemetry log</p> <h2>SYNOPSIS</h2>
<pre><code>ao-telem [--crc] {flight.telem} ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-c | --crc</dt> 
<dd>This option makes ao-telem analyze records with CRC errors. By default, these records are skipped.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>ao-telem</i> reads the specified telemetry log and display the contents of each record.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
