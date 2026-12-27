---
title: "SPI_commit(3)"
name: "spi_commit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spi_commit/"
description: "SPI_commit, SPI_commit_and_chain – commit the current transaction"
---

<p>SPI_commit, SPI_commit_and_chain – commit the current transaction</p> <h2>SYNOPSIS</h2>
<pre><code>void SPI_commit(void)
void SPI_commit_and_chain(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>SPI_commit</b> commits the current transaction. It is approximately equivalent to running the SQL command <b>COMMIT</b>. After the transaction is committed, a new transaction is automatically started using default transaction characteristics, so that the caller can continue using SPI facilities. If there is a failure during commit, the current transaction is instead rolled back and a new transaction is started, after which the error is thrown in the usual way.</p>
<p><b>SPI_commit_and_chain</b> is the same, but the new transaction is started with the same transaction characteristics as the just finished one, like with the SQL command <b>COMMIT AND CHAIN</b>.</p>
<p>These functions can only be executed if the SPI connection has been set as nonatomic in the call to <b>SPI_connect_ext</b>.</p>
