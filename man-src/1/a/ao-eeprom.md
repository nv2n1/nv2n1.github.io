---
title: "ao-eeprom(1)"
name: "ao-eeprom"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-eeprom/"
description: "ao-eeprom – Analyze an eeprom log"
---

<p>ao-eeprom – Analyze an eeprom log</p> <h2>SYNOPSIS</h2>
<pre><code>ao-eeprom [--raw] [--csum] [--verbose] [--len &lt;record-len&gt;] {flight.eeprom} ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-r | --raw</dt> 
<dd>This option makes ao-eeprom dump the raw bytes of each log record in hex format.</dd> 
<dt>-c | --csum</dt> 
<dd>This option makes ao-eeprom dump records that have checksum errors. By default, ao-eeprom skips such records. -v | --verbose This option makes ao-eeprom report when records are skipped due to checksum errors. -l &lt;record-len&gt; | --len &lt;record-len Specify the eeprom record length rather than letting ao-eeprom automatically determine it based on the file contents.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>ao-eeprom</i> reads the specified eeprom log and display the contents of each record.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
