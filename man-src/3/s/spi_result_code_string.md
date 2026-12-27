---
title: "SPI_result_code_string(3)"
name: "spi_result_code_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_result_code_string/"
description: "SPI_result_code_string – return error code as string"
---

<p>SPI_result_code_string – return error code as string</p> <h2>SYNOPSIS</h2>
<pre><code>const char * SPI_result_code_string(int code);</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_result_code_string</b> returns a string representation of the result code returned by various SPI functions or stored in <i>SPI_result</i>.</p> <h2>ARGUMENTS</h2>
<p>int <i>code</i></p>
<p>result code</p> <h2>RETURN VALUE</h2>
<p>A string representation of the result code.</p>
