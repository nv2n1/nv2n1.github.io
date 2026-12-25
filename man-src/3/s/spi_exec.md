---
title: "spi_exec(3)"
name: "spi_exec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_exec/"
description: "SPI_exec – execute a read/write command"
---

<p>SPI_exec – execute a read/write command</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_exec(const char * command, long count)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_exec</b> is the same as <b>SPI_execute</b>, with the latter's <i>read_only</i> parameter always taken as false.</p> <h2>ARGUMENTS</h2>
<p>const char * <i>command</i></p>
<p>string containing command to execute</p>
<p>long <i>count</i></p>
<p>maximum number of rows to return, or 0 for no limit</p> <h2>RETURN VALUE</h2>
<p>See <b>SPI_execute</b>.</p>
