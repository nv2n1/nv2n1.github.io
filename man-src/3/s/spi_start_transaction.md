---
title: "SPI_start_transaction(3)"
name: "spi_start_transaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_start_transaction/"
description: "SPI_start_transaction – obsolete function"
---

<p>SPI_start_transaction – obsolete function</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_start_transaction(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_start_transaction</b> does nothing, and exists only for code compatibility with earlier PostgreSQL releases. It used to be required after calling <b>SPI_commit</b> or <b>SPI_rollback</b>, but now those functions start a new transaction automatically.</p>
