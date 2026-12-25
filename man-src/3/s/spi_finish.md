---
title: "spi_finish(3)"
name: "spi_finish"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_finish/"
description: "SPI_finish – disconnect a C function from the SPI manager"
---

<p>SPI_finish – disconnect a C function from the SPI manager</p> <h2>SYNOPSIS</h2>
<pre><code>int SPI_finish(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_finish</b> closes an existing connection to the SPI manager. You must call this function after completing the SPI operations needed during your C function's current invocation. You do not need to worry about making this happen, however, if you abort the transaction via elog(ERROR). In that case SPI will clean itself up automatically.</p> <h2>RETURN VALUE</h2>
<p>SPI_OK_FINISH</p>
<p>if properly disconnected</p>
<p>SPI_ERROR_UNCONNECTED</p>
<p>if called from an unconnected C function</p>
