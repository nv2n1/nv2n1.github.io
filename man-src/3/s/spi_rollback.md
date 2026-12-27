---
title: "SPI_rollback(3)"
name: "spi_rollback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_rollback/"
description: "SPI_rollback, SPI_rollback_and_chain – abort the current transaction"
---

<p>SPI_rollback, SPI_rollback_and_chain – abort the current transaction</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_rollback(void)
void SPI_rollback_and_chain(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_rollback</b> rolls back the current transaction. It is approximately equivalent to running the SQL command <b>ROLLBACK</b>. After the transaction is rolled back, a new transaction is automatically started using default transaction characteristics, so that the caller can continue using SPI facilities.</p>
<p><b>SPI_rollback_and_chain</b> is the same, but the new transaction is started with the same transaction characteristics as the just finished one, like with the SQL command <b>ROLLBACK AND CHAIN</b>.</p>
<p>These functions can only be executed if the SPI connection has been set as nonatomic in the call to <b>SPI_connect_ext</b>.</p>
