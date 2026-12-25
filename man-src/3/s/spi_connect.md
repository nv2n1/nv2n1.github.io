---
title: "spi_connect(3)"
name: "spi_connect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_connect/"
description: "SPI_connect, SPI_connect_ext – connect a C function to the SPI manager"
---

<p>SPI_connect, SPI_connect_ext – connect a C function to the SPI manager</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_connect(void)
int SPI_connect_ext(int options)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_connect</b> opens a connection from a C function invocation to the SPI manager. You must call this function if you want to execute commands through SPI. Some utility SPI functions can be called from unconnected C functions.</p>
<p><b>SPI_connect_ext</b> does the same but has an argument that allows passing option flags. Currently, the following option values are available:</p>
<p>SPI_OPT_NONATOMIC</p>
<p>Sets the SPI connection to be nonatomic, which means that transaction control calls (<b>SPI_commit</b>, <b>SPI_rollback</b>) are allowed. Otherwise, calling those functions will result in an immediate error.</p>
<p>SPI_connect() is equivalent to SPI_connect_ext(0).</p> <h2>RETURN VALUE</h2>
<p>SPI_OK_CONNECT</p>
<p>on success</p>
<p>The fact that these functions return int not void is historical. All failure cases are reported via <b>ereport</b> or <b>elog</b>. (In versions before PostgreSQL v10, some but not all failures would be reported with a result value of SPI_ERROR_CONNECT.)</p>
