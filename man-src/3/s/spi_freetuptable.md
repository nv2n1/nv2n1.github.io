---
title: "spi_freetuptable(3)"
name: "spi_freetuptable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_freetuptable/"
description: "SPI_freetuptable – free a row set created by SPI_execute or a similar function"
---

<p>SPI_freetuptable – free a row set created by <b>SPI_execute</b> or a similar function</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_freetuptable(SPITupleTable * tuptable)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_freetuptable</b> frees a row set created by a prior SPI command execution function, such as <b>SPI_execute</b>. Therefore, this function is often called with the global variable <i>SPI_tuptable</i> as argument.</p>
<p>This function is useful if an SPI-using C function needs to execute multiple commands and does not want to keep the results of earlier commands around until it ends. Note that any unfreed row sets will be freed anyway at <b>SPI_finish</b>. Also, if a subtransaction is started and then aborted within execution of an SPI-using C function, SPI automatically frees any row sets created while the subtransaction was running.</p>
<p>Beginning in PostgreSQL 9.3, <b>SPI_freetuptable</b> contains guard logic to protect against duplicate deletion requests for the same row set. In previous releases, duplicate deletions would lead to crashes.</p> <h2>ARGUMENTS</h2>
<p>SPITupleTable * <i>tuptable</i></p>
<p>pointer to row set to free, or NULL to do nothing</p>
